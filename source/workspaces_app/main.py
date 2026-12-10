#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: Apache-2.0

# Standard Library
import calendar
import os
import time
import typing
from functools import partial
from typing import Any, Union

# AWS Libraries
import boto3
import botocore
import botocore.credentials
from aws_lambda_powertools import Logger

# Cost Optimizer for Amazon Workspaces
import workspaces_app.utils.date_utils as date_utils
from workspaces_app.account_registry import (
    AccountInfo,
    AccountRegistry,
    get_account_registry,
)
from workspaces_app.directory_reader import DirectoryReader
from workspaces_app.utils.dashboard_metrics import DashboardMetrics
from workspaces_app.utils.s3_utils import upload_report
from workspaces_app.utils.solution_metrics import SolutionMetricsHelper

logger = Logger(service="wco_main")
log_level = str(os.getenv("LogLevel", "INFO"))
logger.setLevel(log_level)

boto_config = botocore.config.Config(
    max_pool_connections=100,
    retries={"max_attempts": 20, "mode": "standard"},
    user_agent_extra=os.getenv("UserAgentString"),
)


def refreshable_session(
    account: AccountInfo,
) -> boto3.session.Session:
    get_credentials_partial = partial(get_credentials, account)
    refreshable_creds = (
        botocore.credentials.RefreshableCredentials.create_from_metadata(
            metadata=get_credentials(account),
            refresh_using=get_credentials_partial,
            method="sts-assume-role",
        )
    )
    session = botocore.session.get_session()
    session._credentials = refreshable_creds
    refreshable_session = boto3.session.Session(botocore_session=session)
    return refreshable_session


def get_credentials(account: AccountInfo) -> dict[str, str]:
    sts_client = boto3.client("sts", config=boto_config)  # use default session
    response = sts_client.assume_role(
        RoleArn=account.role_name, RoleSessionName="SessionName"
    )
    credentials = response.get("Credentials")
    return {
        "access_key": credentials.get("AccessKeyId"),
        "secret_key": credentials.get("SecretAccessKey"),
        "token": credentials.get("SessionToken"),
        "expiry_time": credentials.get("Expiration").isoformat(),
    }


def ecs_handler() -> None:
    """Perform workspaces management tasks and upload reports."""
    logger.info("Begin ECS task handler.")
    stack_parameters = get_stack_parameters()
    date_time_values = date_utils.get_date_time_values_for_processing()
    solution_metrics_helper = SolutionMetricsHelper(stack_parameters)
    solution_metrics_helper.start_timer()
    partition = get_partition()
    valid_workspaces_regions = get_valid_workspaces_regions(partition)
    regions = process_input_regions(os.getenv("Regions"), valid_workspaces_regions)
    current_account = get_account()
    # Policy: always perform workspaces management on the current account
    accounts = [current_account]
    account_registry: AccountRegistry = get_account_registry(boto3.session.Session())
    accounts.extend(account_registry.get_accounts())

    dashboard_metrics = DashboardMetrics()
    is_dry_run = stack_parameters.get("DryRun")
    terminate_unused_workspaces = stack_parameters.get("TerminateUnusedWorkspaces")
    aggregated_csv = (
        "WorkspaceID,Billable Hours,Usage Threshold,Change Reported,Bundle Type,Initial Mode,New Mode,"
        "Username,Computer Name,DirectoryId,WorkspaceTerminated,insessionlatency,cpuusage,memoryusage,"
        "rootvolumediskusage,uservolumediskusage,udppacketlossrate,Tags,WorkspaceType,ReportDate\n"
    )
    total_directories = 0
    list_workspaces_processed = []
    for account in accounts:
        try:
            spoke_session = None
            if account != current_account:
                try:
                    spoke_session = refreshable_session(account)
                except botocore.exceptions.ClientError as e:
                    if e.response.get("Error", {}).get("Code") != "AccessDenied":
                        raise
                    # Expected after a spoke stack is deleted: the registry entry can
                    # remain, but its role no longer exists or no longer trusts the hub.
                    logger.warning(
                        f"Skipping account ending {account.account_id[-4:]}: cannot assume "
                        f"the spoke role. If the spoke stack was removed, delete its entry "
                        f"from the spoke account table."
                    )
                    continue
            else:
                spoke_session = boto3.session.Session()

            (
                report_csv,
                directory_count,
                workspaces_processed,
            ) = process_directories(
                spoke_session,
                regions,
                stack_parameters,
                date_time_values,
                dashboard_metrics,
            )

            aggregated_csv = aggregated_csv + report_csv
            total_directories = total_directories + directory_count
            list_workspaces_processed.append(workspaces_processed)
        except Exception as e:
            logger.exception(
                f"Error processing workspaces for account {account}: {str(e)}"
            )

    upload_report(
        boto3.session.Session(), date_time_values, stack_parameters, aggregated_csv
    )

    solution_metrics_helper.report_metrics(
        list_workspaces_processed,
        dashboard_metrics.total_workspaces,
        total_directories,
        len(regions),
    )

    execution_time = round(solution_metrics_helper._timer.get_elapsed_time() / 60, 2)
    dashboard_metrics.publish_metrics(
        execution_time, is_dry_run, terminate_unused_workspaces
    )

    logger.info("Completed ECS task handler.")


def get_stack_parameters() -> dict[str, any]:
    """This method gets the input parameters for the stack."""
    logger.debug("Setting the stack parameters")
    stack_parameters = {}
    for parameter in {
        "LogLevel",
        "DryRun",
        "TestEndOfMonth",
        "SendAnonymousData",
        "SolutionVersion",
        "SolutionID",
        "UUID",
        "BucketName",
        "ValueLimit",
        "StandardLimit",
        "PerformanceLimit",
        "PowerLimit",
        "PowerProLimit",
        "GraphicsG4dnLimit",
        "GraphicsProG4dnLimit",
        "GeneralPurpose4xlargeLimit",
        "GeneralPurpose8xlargeLimit",
        "TerminateUnusedWorkspaces",
        "UsageTable",
        "UserSessionTable",
    }:
        value = os.environ[parameter]
        if value.isspace():
            message = "No value for stack parameter: {}".format(parameter)
            logger.error(message)
            raise ValueError(message)
        stack_parameters[parameter] = value
        logger.info("Parameter: %s, Value: %s", parameter, value)

    # Override stack param if it is actually the last day of the month
    set_end_of_month(stack_parameters)

    logger.debug("Successfully set the stack parameters")
    return stack_parameters


def set_end_of_month(stack_parameters: dict[str, any]) -> None:
    """This method sets the end of the month property for the object `stack_parameter`"""
    logger.debug("Setting the TestEndOfMonth parameter")
    today = int(time.strftime("%d", time.gmtime()))
    last_day = calendar.monthrange(
        int(time.strftime("%Y", time.gmtime())), int(time.strftime("%m", time.gmtime()))
    )[1]
    if today == last_day:
        stack_parameters["TestEndOfMonth"] = "Yes"
        logger.info("Last day of month, setting TestEndOfMonth to Yes")
        logger.info(
            "It is the last day of the month, last day is %s and today is %s",
            last_day,
            today,
        )
    else:
        logger.info(
            "It is NOT the last day of the month, last day is %s and today is %s",
            last_day,
            today,
        )
    logger.debug(
        "Set the TestEndOfMonth parameter as {}".format(
            stack_parameters["TestEndOfMonth"]
        )
    )


def get_partition() -> str:
    """
    This method gets the partition based the STS caller identity.
    """
    logger.debug("Getting the value for the partition")
    my_session = boto3.session.Session()
    sts_client = my_session.client("sts", config=boto_config)
    partition = sts_client.get_caller_identity()["Arn"].split(":")[1]
    logger.debug("Returning the partition value as {}".format(partition))
    return partition


def get_account() -> str:
    """This method gets the partition based the STS caller identity."""
    logger.debug("Getting the value for the account")
    my_session = boto3.session.Session()
    sts_client = my_session.client("sts", config=boto_config)
    account = sts_client.get_caller_identity()["Account"]
    logger.debug("Returning the account value as %s", account)
    return account


# WorkSpaces Personal Regions, used together with the SDK's endpoint data so that an older
# SDK version can't drop a supported Region.
# Source: https://docs.aws.amazon.com/general/latest/gr/wsp.html
STATIC_WORKSPACES_REGIONS: dict[str, list[str]] = {
    "aws": [
        "af-south-1",
        "ap-northeast-1",
        "ap-northeast-2",
        "ap-south-1",
        "ap-southeast-1",
        "ap-southeast-2",
        "ap-southeast-5",
        "ca-central-1",
        "eu-central-1",
        "eu-west-1",
        "eu-west-2",
        "eu-west-3",
        "il-central-1",
        "sa-east-1",
        "us-east-1",
        "us-east-2",
        "us-west-2",
    ],
    "aws-us-gov": ["us-gov-east-1", "us-gov-west-1"],
    "aws-cn": ["cn-northwest-1"],
    "aws-iso": ["us-iso-east-1", "us-iso-west-1"],
    "aws-iso-b": ["us-isob-east-1"],
}


def get_valid_workspaces_regions(partition: str) -> list[str]:
    """
    :param: partition: AWS partition
    :return: List of supported AWS region
    This method returns the list of AWS regions where the Workspaces service is supported.
    It combines the SDK's endpoint data with a static list, so a Region missing from one
    source is still included.
    """
    logger.debug(
        "Getting the regions where Workspace service is supported for partition {}".format(
            partition
        )
    )
    regions = set(STATIC_WORKSPACES_REGIONS.get(partition, []))
    try:
        regions.update(
            boto3.session.Session().get_available_regions("workspaces", partition)
        )
    except Exception as e:
        logger.exception(
            "Error getting the regions for the workspaces. Using the static list of regions: {}".format(
                e
            )
        )
    list_valid_workspaces_regions = sorted(regions)
    logger.debug(
        "Returning the regions where Workspace service is supported as {}".format(
            list_valid_workspaces_regions
        )
    )
    return list_valid_workspaces_regions


def process_input_regions(
    requested_regions: str, valid_workspaces_regions: typing.List[str]
) -> typing.Set[str]:
    """
    :param:valid_workspaces_regions: List of AWS regions where Workspace service is supported.
    :return: List of AWS regions which the solution will process based on the customer input
    This function returns the intersection of the customer's input regions and the valid
    workspaces regions, and logs a warning for any requested region that isn't processed.
    If no regions are provided, all valid regions are used.
    """
    logger.debug(
        "Checking the input regions for the solution and finding the valid regions"
    )
    logger.debug("The input regions for the solution are: {}".format(requested_regions))
    if not len(requested_regions):
        set_workspace_regions = set(valid_workspaces_regions)
    else:
        input_regions = {
            region.replace('"', "").strip() for region in requested_regions.split(",")
        }
        input_regions.discard("")
        set_workspace_regions = input_regions & set(valid_workspaces_regions)
        dropped = input_regions - set_workspace_regions
        if dropped:
            logger.warning(
                "Requested regions not processed because they aren't in the list of supported WorkSpaces regions: {}".format(
                    sorted(dropped)
                )
            )
    logger.debug(
        "The final list of regions to process based on the input regions is {}".format(
            set_workspace_regions
        )
    )
    return set_workspace_regions


def get_workspaces_directories(
    session: boto3.session.Session, region: str
) -> typing.List[dict]:
    """
    :param: AWS region
    :return: List of workspace directories for a given region.
    This method returns the list of AWS directories in the given region.
    """
    logger.debug("Getting the workspace directories for the region {}".format(region))
    list_directories = []
    try:
        workspace_client = session.client(
            "workspaces", region_name=region, config=boto_config
        )
        logger.info("Scanning Workspace Directories for Region %s", region)
        response = workspace_client.describe_workspace_directories()
        list_directories = response.get("Directories", [])
        next_token = response.get("NextToken", None)
        while next_token is not None:
            response = workspace_client.describe_workspace_directories(
                NextToken=next_token
            )
            list_directories.extend(response.get("Directories", []))
            next_token = response.get("NextToken", None)
    except (botocore.exceptions.ClientError, botocore.exceptions.BotoCoreError) as e:
        logger.exception(
            "Error while getting the list of Directories for region {}. Error: {}".format(
                region, e
            )
        )
    logger.debug("Returning the list of directories as {}".format(list_directories))
    return list_directories


def process_directories(
    session: boto3.session.Session,
    workspaces_regions: typing.Set[str],
    stack_parameters: dict[str, any],
    date_time_values: dict[str, any],
    dashboard_metrics: DashboardMetrics,
) -> tuple[Union[int, Any], Union[str, Any], Union[int, Any], list[list[dict]],]:
    """
    :param workspaces_regions: List of AWS regions.
    :param stack_parameters: Dictionary containing parameters used in the stack.
    :param date_time_values: Dictionary of various relevant date strings.
    :return: The total number of workspaces processed, the aggregated report data,
        the number of directories processed, and a list of the workspaces processed.
    This method processes all the workspaces for the given list of AWS regions.
    """
    logger.debug(
        "Processing the workspaces for the list of regions {}".format(
            workspaces_regions
        )
    )
    aggregated_csv = ""
    directory_count = 0
    list_workspaces_processed = []
    for region in workspaces_regions:
        list_directories = get_workspaces_directories(session, region)
        for directory in list_directories:
            try:
                logger.debug("Processing the directory {}".format(directory))
                directory_count = directory_count + 1
                directory_params = {
                    "DirectoryId": directory.get("DirectoryId"),
                    "Region": region,
                    "DateTimeValues": date_time_values,
                    "Directory": directory,
                    "AnonymousDataEndpoint": "https://metrics.awssolutionsbuilder.com/generic",
                }
                directory_reader = DirectoryReader(session, region)
                (
                    workspace_count,
                    list_workspaces,
                    directory_csv,
                ) = directory_reader.process_directory(
                    stack_parameters, directory_params, dashboard_metrics
                )
                dashboard_metrics.update_total_workspaces(workspace_count)
                list_workspaces_processed.append(list_workspaces)
                aggregated_csv = aggregated_csv + directory_csv
            except Exception as e:
                logger.exception(
                    "Error while processing the directory {}. Encountered the following error: {}".format(
                        directory.get("DirectoryId"), e
                    )
                )

    return (aggregated_csv, directory_count, list_workspaces_processed)


if __name__ == "__main__":
    ecs_handler()

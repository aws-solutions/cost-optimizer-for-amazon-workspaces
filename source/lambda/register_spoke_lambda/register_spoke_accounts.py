#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: Apache-2.0

# Standard Library
import os

# AWS Libraries
from aws_lambda_powertools import Logger

# Cost Optimizer for Amazon Workspaces
from register_spoke_lambda.dynamodb_table import DynamoDBTable
from register_spoke_lambda.request_event import RequestEvent

# Initialize logger
logger = Logger(service="register_spoke_accounts")
log_level = str(os.getenv("LOG_LEVEL", "INFO"))
logger.setLevel(log_level)

DYNAMO_DB_TABLE_NAME = os.environ.get("DDB_TABLE_NAME")
SPOKE_ROLE_NAME_PREFIX = os.environ.get(
    "SPOKE_ROLE_NAME_PREFIX", "Workspaces-Admin-Spoke"
)
STATUS_CODE_SUCCESS = "Success"
STATUS_CODE_FAILED = "Failed"
SUCCESS_MESSAGE = "Successfully processed the request"
FAILED_MESSAGE = "Error while processing the request"


def expected_role_arn(partition: str, account_id: str) -> str:
    """
    The only spoke role the hub can assume: the spoke must be deployed in the hub's region,
    and the hub's ECS task role may only assume <prefix>-<hub region> roles.
    """
    region = os.environ["AWS_REGION"]
    return f"arn:{partition}:iam::{account_id}:role/{SPOKE_ROLE_NAME_PREFIX}-{region}"


def partition_from_context(context) -> str:
    return context.invoked_function_arn.split(":")[1]


def lambda_handler(event, context):
    """
    Invoked directly by the spoke account's registration custom resource.

    A direct invocation carries no verified caller identity, so the payload cannot be trusted:
    - Register is accepted only for the exact role ARN the hub can assume in the named account.
      Any other account cannot make use of such an entry, because the spoke role trusts only the hub.
    - Unregister is ignored, because a request naming another account could otherwise remove it.
      The entry stays until the spoke role is removed, after which the hub skips the account.

    :param: event: event from spoke lambda function
    :param: context: lambda context
    :return: response object: success response message.
    """
    logger.info("Executing Lambda handler")
    response = {"status": {"code": STATUS_CODE_SUCCESS, "message": SUCCESS_MESSAGE}}
    try:
        request_event = RequestEvent.from_json(event)
        role_arn = expected_role_arn(
            partition_from_context(context), request_event.account_id
        )
        if request_event.role_arn != role_arn:
            raise ValueError(
                "Role Arn does not match the spoke role expected for the account."
            )
        dynamodb_table = DynamoDBTable(DYNAMO_DB_TABLE_NAME)
        if request_event.request_type == RequestEvent.RequestType.REGISTER.value:
            dynamodb_table.put_item(request_event.account_id, role_arn)
        elif request_event.request_type == RequestEvent.RequestType.UNREGISTER.value:
            logger.warning(
                f"Unregister ignored for account ending {request_event.account_id[-4:]}: "
                "direct invocations are not authenticated. The entry stays until the spoke role is removed."
            )
    except Exception as e:
        logger.error(f"Following error occurred when registering spoke account: {e}")
        response.update(
            {
                "status": {
                    "code": STATUS_CODE_FAILED,
                    "message": FAILED_MESSAGE,
                    "error": str(e),
                }
            }
        )

    return response

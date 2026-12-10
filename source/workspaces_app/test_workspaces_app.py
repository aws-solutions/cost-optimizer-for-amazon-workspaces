#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: Apache-2.0

# Standard Library
import os
import unittest
from time import struct_time

# Third Party Libraries
import main
import pytest

# AWS Libraries
import boto3
from botocore import stub
from botocore.exceptions import ClientError

# Cost Optimizer for Amazon Workspaces
from workspaces_app.account_registry import AccountInfo


@pytest.fixture(scope="module", autouse=True)
def aws_credentials():
    os.environ["AWS_ACCESS_KEY_ID"] = "testing"
    os.environ["AWS_SECRET_ACCESS_KEY"] = "testing"
    os.environ["AWS_SECURITY_TOKEN"] = "testing"
    os.environ["AWS_SESSION_TOKEN"] = "testing"
    os.environ["AWS_DEFAULT_REGION"] = "us-east-1"
    os.environ["SOLUTION_ID"] = "SOTestID"
    os.environ["AWS_ACCOUNT"] = "123456789012"


def test_process_input_regions_1():
    valid_workspaces_regions = ["us-east-1"]
    result = main.process_input_regions([], valid_workspaces_regions)
    assert result == {"us-east-1"}


def test_process_input_regions_2():
    valid_workspaces_regions = ["us-east-1", "us-west-2"]
    result = main.process_input_regions(
        "us-west-2, us-east-1, us-east-2", valid_workspaces_regions
    )
    assert result == {"us-east-1", "us-west-2"}


def test_process_input_regions_3():
    valid_workspaces_regions = ["us-east-1", "us-west-2"]
    result = main.process_input_regions(
        '"us-west-2", "us-east-1", us-east-2', valid_workspaces_regions
    )
    assert result == {"us-east-1", "us-west-2"}


def test_process_input_regions_4():
    valid_workspaces_regions = ["us-east-1", "us-west-2"]
    result = main.process_input_regions(
        '"us-west-2", , "us-east-1",', valid_workspaces_regions
    )
    assert result == {"us-east-1", "us-west-2"}


def test_process_input_regions_5():
    valid_workspaces_regions = ["us-east-1", "us-west-2"]
    result = main.process_input_regions(
        '"us-west-2", us-east-2, 1234,ajdfbkjfb', valid_workspaces_regions
    )
    assert result == {"us-west-2"}


def test_process_input_regions_warns_for_dropped_regions():
    with unittest.mock.patch.object(main, "logger") as mock_logger:
        result = main.process_input_regions(
            "us-east-1, us-west-1, not_a_region", ["us-east-1"]
        )
    assert result == {"us-east-1"}
    warnings = " ".join(str(c) for c in mock_logger.warning.call_args_list)
    assert "us-west-1" in warnings and "not_a_region" in warnings


def test_process_input_regions_no_warning_for_known_regions():
    with unittest.mock.patch.object(main, "logger") as mock_logger:
        result = main.process_input_regions(
            "us-east-1, us-east-2", ["us-east-1", "us-east-2"]
        )
    assert result == {"us-east-1", "us-east-2"}
    mock_logger.warning.assert_not_called()


@unittest.mock.patch("boto3.session.Session")
def test_get_partition(mock_session):
    sts_client = boto3.client("sts")
    stub_sts = stub.Stubber(sts_client)
    partition = "some-partition"
    stub_sts.add_response(
        "get_caller_identity",
        {
            "UserId": "string",
            "Account": "111111111111",
            "Arn": f"arn:{partition}:iam::111111111111:user/root",
        },
    )
    mock_session.return_value.client.return_value = sts_client
    stub_sts.activate()
    assert main.get_partition() == partition
    stub_sts.deactivate()


@unittest.mock.patch("boto3.session.Session")
def test_get_account(mock_session):
    sts_client = boto3.client("sts")
    stub_sts = stub.Stubber(sts_client)
    account = "111111111111"
    stub_sts.add_response(
        "get_caller_identity",
        {
            "UserId": "string",
            "Account": account,
            "Arn": "arn:some-partition:iam::111111111111:user/root",
        },
    )
    mock_session.return_value.client.return_value = sts_client
    stub_sts.activate()
    assert main.get_account() == account
    stub_sts.deactivate()


@unittest.mock.patch("boto3.session.Session")
def test_get_valid_workspaces_regions_includes_regions_missing_from_sdk(mock_session):
    # An older SDK without us-east-2, eu-west-3 or ap-southeast-5 must not drop them
    mock_session.return_value.get_available_regions.return_value = [
        "us-east-1",
        "us-west-2",
    ]
    regions = main.get_valid_workspaces_regions("aws")
    for region in [
        "us-east-1",
        "us-east-2",
        "eu-west-3",
        "ap-southeast-5",
        "il-central-1",
    ]:
        assert region in regions
    assert regions == sorted(regions)


@unittest.mock.patch("boto3.session.Session")
def test_get_valid_workspaces_regions_includes_new_sdk_regions(mock_session):
    mock_session.return_value.get_available_regions.return_value = [
        "us-east-1",
        "xx-new-1",
    ]
    assert "xx-new-1" in main.get_valid_workspaces_regions("aws")


@unittest.mock.patch("boto3.session.Session")
def test_get_valid_workspaces_regions_static_fallback_on_error(mock_session):
    mock_session.return_value.get_available_regions.side_effect = Exception("boom")
    for partition, expected in main.STATIC_WORKSPACES_REGIONS.items():
        assert main.get_valid_workspaces_regions(partition) == sorted(expected)
    assert main.get_valid_workspaces_regions("aws-us-gov") == [
        "us-gov-east-1",
        "us-gov-west-1",
    ]


@unittest.mock.patch.dict(
    os.environ,
    {
        "LogLevel": "1",
        "DryRun": "1",
        "TestEndOfMonth": "1",
        "SendAnonymousData": "1",
        "SolutionVersion": "1",
        "SolutionID": "1",
        "UUID": "1",
        "BucketName": "1",
        "ValueLimit": "1",
        "StandardLimit": "1",
        "PerformanceLimit": "1",
        "PowerLimit": "1",
        "PowerProLimit": "1",
        "GraphicsG4dnLimit": "1",
        "GraphicsProG4dnLimit": "1",
        "GeneralPurpose4xlargeLimit": "1",
        "GeneralPurpose8xlargeLimit": "1",
        "UsageTable": "1",
        "UserSessionTable": "1",
    },
)
def test_get_stack_parameters_keyerror_missing_env_TerminateUnusedWorkspaces():
    try:
        main.get_stack_parameters()
    except KeyError as e:
        assert str(e.args[0]) in "TerminateUnusedWorkspaces"


stack_parameters = {
    "LogLevel": "1",
    "DryRun": "1",
    "TestEndOfMonth": "1",
    "SendAnonymousData": "1",
    "SolutionVersion": "1",
    "SolutionID": "1",
    "UUID": "1",
    "BucketName": "1",
    "ValueLimit": "1",
    "StandardLimit": "1",
    "PerformanceLimit": "1",
    "PowerLimit": "1",
    "PowerProLimit": "1",
    "GraphicsG4dnLimit": "1",
    "GraphicsProG4dnLimit": "1",
    "GeneralPurpose4xlargeLimit": "1",
    "GeneralPurpose8xlargeLimit": "1",
    "TerminateUnusedWorkspaces": "1",
    "UsageTable": "1",
    "UserSessionTable": "1",
}


@unittest.mock.patch.dict(os.environ, stack_parameters)
@unittest.mock.patch(
    "time.gmtime",
    unittest.mock.MagicMock(return_value=struct_time((2023, 1, 1, 1, 1, 1, 6, 1, 0))),
)
def test_get_stack_parameters():
    assert main.get_stack_parameters() == stack_parameters


@unittest.mock.patch(
    "time.gmtime",
    unittest.mock.MagicMock(return_value=struct_time((2023, 1, 31, 1, 1, 1, 2, 31, 0))),
)
def test_set_end_of_month_TestEndOfMonth_set():
    stack_parameters = {"TestEndOfMonth": "No"}
    main.set_end_of_month(stack_parameters)
    assert stack_parameters["TestEndOfMonth"] == "Yes"


@unittest.mock.patch(
    "time.gmtime",
    unittest.mock.MagicMock(return_value=struct_time((2023, 1, 1, 1, 1, 1, 6, 1, 0))),
)
def test_set_end_of_month_TestEndOfMonth_untouched():
    stack_parameters = {"TestEndOfMonth": "No"}
    main.set_end_of_month(stack_parameters)
    assert stack_parameters["TestEndOfMonth"] == "No"


def _run_ecs_handler_with_spokes(refreshable_session_side_effect):
    spokes = [
        AccountInfo(
            "111111111111",
            "arn:aws:iam::111111111111:role/Workspaces-Admin-Spoke-us-east-1",
        ),
        AccountInfo(
            "222222222222",
            "arn:aws:iam::222222222222:role/Workspaces-Admin-Spoke-us-east-1",
        ),
    ]
    registry = unittest.mock.Mock()
    registry.get_accounts.return_value = spokes
    patches = {
        "get_stack_parameters": unittest.mock.Mock(
            return_value={"DryRun": "Yes", "TerminateUnusedWorkspaces": "No"}
        ),
        "SolutionMetricsHelper": unittest.mock.Mock(
            return_value=unittest.mock.Mock(
                _timer=unittest.mock.Mock(
                    get_elapsed_time=unittest.mock.Mock(return_value=60)
                )
            )
        ),
        "get_partition": unittest.mock.Mock(return_value="aws"),
        "get_valid_workspaces_regions": unittest.mock.Mock(return_value=["us-east-1"]),
        "process_input_regions": unittest.mock.Mock(return_value=["us-east-1"]),
        "get_account": unittest.mock.Mock(return_value="999999999999"),
        "get_account_registry": unittest.mock.Mock(return_value=registry),
        "refreshable_session": unittest.mock.Mock(
            side_effect=refreshable_session_side_effect
        ),
        "process_directories": unittest.mock.Mock(return_value=("", 0, 0)),
        "upload_report": unittest.mock.Mock(),
        "DashboardMetrics": unittest.mock.Mock(),
    }
    with unittest.mock.patch.multiple(main, **patches), unittest.mock.patch.object(
        main.date_utils, "get_date_time_values_for_processing", return_value={}
    ), unittest.mock.patch.object(main, "logger") as mock_logger:
        main.ecs_handler()
    return patches, mock_logger


def test_ecs_handler_skips_spoke_with_access_denied():
    access_denied = ClientError(
        {"Error": {"Code": "AccessDenied", "Message": "denied"}}, "AssumeRole"
    )

    def side_effect(account):
        if account.account_id == "111111111111":
            raise access_denied
        return unittest.mock.Mock()

    patches, mock_logger = _run_ecs_handler_with_spokes(side_effect)
    # hub account + the reachable spoke are processed; the stale spoke is skipped with a warning
    assert patches["process_directories"].call_count == 2
    mock_logger.warning.assert_called_once()
    mock_logger.exception.assert_not_called()


def test_ecs_handler_logs_other_assume_role_errors():
    throttled = ClientError(
        {"Error": {"Code": "Throttling", "Message": "slow down"}}, "AssumeRole"
    )

    def side_effect(account):
        if account.account_id == "111111111111":
            raise throttled
        return unittest.mock.Mock()

    patches, mock_logger = _run_ecs_handler_with_spokes(side_effect)
    assert patches["process_directories"].call_count == 2
    mock_logger.warning.assert_not_called()
    mock_logger.exception.assert_called_once()

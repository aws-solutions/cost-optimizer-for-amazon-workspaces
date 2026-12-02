#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: Apache-2.0

# Standard Library
import os
from unittest.mock import patch

patch.dict(os.environ, {"DDB_TABLE_NAME": "test"}).start()
patch.dict(os.environ, {"AWS_DEFAULT_REGION": "us-east-1"}).start()
patch.dict(os.environ, {"AWS_REGION": "us-east-1"}).start()

# Third Party Libraries
import pytest

# Cost Optimizer for Amazon Workspaces
import register_spoke_lambda.register_spoke_accounts as register_spoke_accounts
from register_spoke_lambda.dynamodb_table import DynamoDBTable

HUB_ACCOUNT = "999999999999"
SPOKE = "111111111111"
OTHER_ACCOUNT = "444455556666"


def spoke_role(account, partition="aws", region="us-east-1"):
    return f"arn:{partition}:iam::{account}:role/Workspaces-Admin-Spoke-{region}"


class MockContext:
    def __init__(self, partition="aws"):
        self.invoked_function_arn = f"arn:{partition}:lambda:us-east-1:{HUB_ACCOUNT}:function:Register-Spoke-Accounts-us-east-1"


SUCCESS = {
    "status": {"code": "Success", "message": "Successfully processed the request"}
}


@pytest.fixture
def table(mocker):
    put = mocker.patch.object(DynamoDBTable, "put_item")
    delete = mocker.patch.object(DynamoDBTable, "delete_item")
    mocker.patch.object(DynamoDBTable, "__init__", return_value=None)
    return put, delete


def test_register_accepts_expected_role(table):
    put, _ = table
    event = {
        "account_id": SPOKE,
        "request_type": "Register",
        "role_arn": spoke_role(SPOKE),
    }
    assert register_spoke_accounts.lambda_handler(event, MockContext()) == SUCCESS
    put.assert_called_once_with(SPOKE, spoke_role(SPOKE))


def test_register_uses_partition_from_context(table):
    put, _ = table
    role = spoke_role(SPOKE, partition="aws-us-gov")
    event = {"account_id": SPOKE, "request_type": "Register", "role_arn": role}
    response = register_spoke_accounts.lambda_handler(event, MockContext("aws-us-gov"))
    assert response == SUCCESS
    put.assert_called_once_with(SPOKE, role)


@pytest.mark.parametrize(
    "role_arn",
    [
        spoke_role(OTHER_ACCOUNT),  # account in the ARN differs from account_id
        f"arn:aws:iam::{SPOKE}:role/Admin",  # wrong role name
        spoke_role(SPOKE, region="us-west-2"),  # wrong region suffix
        spoke_role(SPOKE, partition="aws-cn"),  # wrong partition
    ],
)
def test_register_rejects_unexpected_role(table, role_arn):
    put, _ = table
    event = {"account_id": SPOKE, "request_type": "Register", "role_arn": role_arn}
    response = register_spoke_accounts.lambda_handler(event, MockContext())
    assert response["status"]["code"] == "Failed"
    put.assert_not_called()


def test_unregister_naming_another_account_changes_nothing(table):
    # Reproduces the reported issue: a direct invocation naming another account
    put, delete = table
    request = {
        "account_id": OTHER_ACCOUNT,
        "role_arn": spoke_role(OTHER_ACCOUNT),
        "request_type": "Unregister",
    }
    assert register_spoke_accounts.lambda_handler(request, MockContext()) == SUCCESS
    delete.assert_not_called()
    put.assert_not_called()


def test_unregister_still_returns_success(table):
    # Old spokes must still be able to delete their stacks
    _, delete = table
    event = {
        "account_id": SPOKE,
        "request_type": "Unregister",
        "role_arn": spoke_role(SPOKE),
    }
    assert register_spoke_accounts.lambda_handler(event, MockContext()) == SUCCESS
    delete.assert_not_called()


def test_malformed_request_is_rejected(table):
    _, delete = table
    event = {
        "account_id": "test",
        "request_type": "Unregister",
        "role_arn": spoke_role(SPOKE),
    }
    response = register_spoke_accounts.lambda_handler(event, MockContext())
    assert response == {
        "status": {
            "code": "Failed",
            "message": "Error while processing the request",
            "error": "Invalid value provided for Account ID.",
        }
    }
    delete.assert_not_called()


def test_payload_with_unexpected_keys_is_rejected(table):
    put, delete = table
    payload = {
        "account": OTHER_ACCOUNT,
        "detail-type": "Unregister",
        "source": "anything",
    }
    response = register_spoke_accounts.lambda_handler(payload, MockContext())
    assert response["status"]["code"] == "Failed"
    put.assert_not_called()
    delete.assert_not_called()

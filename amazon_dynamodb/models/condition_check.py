from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.return_values_on_condition_check_failure_amazon_dynamo_db_bulk_operation_api import (
    ReturnValuesOnConditionCheckFailureAmazonDynamoDbBulkOperationApiOrStr,
)


class ConditionCheck(SdkBaseModel):
    key: dict[str, AttributeValue] = Field(alias="Key")
    """The primary key of the item to be checked. Each element consists of an attribute name and a value for that
    attribute."""

    table_name: str = Field(alias="TableName")
    """Name of the table for the check item request. You can also provide the Amazon Resource Name (ARN) of the table in
    this parameter."""

    condition_expression: str = Field(alias="ConditionExpression")
    """A condition that must be satisfied in order for a conditional update to succeed. For more information, see
    Condition expressions in the Amazon DynamoDB Developer Guide."""

    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in an expression. For more information, see Expression
    attribute names in the Amazon DynamoDB Developer Guide."""

    expression_attribute_values: Optional[dict[str, AttributeValue]] = Field(
        default=UNSET, alias="ExpressionAttributeValues"
    )
    """One or more values that can be substituted in an expression. For more information, see Condition expressions in
    the Amazon DynamoDB Developer Guide."""

    return_values_on_condition_check_failure: Optional[
        ReturnValuesOnConditionCheckFailureAmazonDynamoDbBulkOperationApiOrStr
    ] = Field(default=UNSET, alias="ReturnValuesOnConditionCheckFailure")
    """Use ReturnValuesOnConditionCheckFailure to get the item attributes if the ConditionCheck condition fails. For
    ReturnValuesOnConditionCheckFailure, the valid values are: NONE and ALL_OLD."""


class ConditionCheckDict(TypedDict):
    key: dict[str, AttributeValueDict]
    table_name: str
    condition_expression: str
    expression_attribute_names: NotRequired[dict[str, str]]
    expression_attribute_values: NotRequired[dict[str, AttributeValueDict]]
    return_values_on_condition_check_failure: NotRequired[
        ReturnValuesOnConditionCheckFailureAmazonDynamoDbBulkOperationApiOrStr
    ]

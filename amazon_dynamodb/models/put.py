from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.return_values_on_condition_check_failure_put import ReturnValuesOnConditionCheckFailurePutOrStr


class Put(SdkBaseModel):
    item: dict[str, AttributeValue] = Field(alias="Item")
    """A map of attribute name to attribute values, representing the primary key of the item to be written by PutItem.
    All of the table's primary key attributes must be specified, and their data types must match those of the table's
    key schema. If any attributes are present in the item that are part of an index key schema for the table, their
    types must match the index key schema."""

    table_name: str = Field(alias="TableName")
    """Name of the table in which to write the item. You can also provide the Amazon Resource Name (ARN) of the table in
    this parameter."""

    condition_expression: Optional[str] = Field(default=UNSET, alias="ConditionExpression")
    """A condition that must be satisfied in order for a conditional update to succeed."""

    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in an expression."""

    expression_attribute_values: Optional[dict[str, AttributeValue]] = Field(
        default=UNSET, alias="ExpressionAttributeValues"
    )
    """One or more values that can be substituted in an expression."""

    return_values_on_condition_check_failure: Optional[ReturnValuesOnConditionCheckFailurePutOrStr] = Field(
        default=UNSET, alias="ReturnValuesOnConditionCheckFailure"
    )
    """Use ReturnValuesOnConditionCheckFailure to get the item attributes if the Put condition fails. For
    ReturnValuesOnConditionCheckFailure, the valid values are: NONE and ALL_OLD."""


class PutDict(TypedDict):
    item: dict[str, AttributeValueDict]
    table_name: str
    condition_expression: NotRequired[str]
    expression_attribute_names: NotRequired[dict[str, str]]
    expression_attribute_values: NotRequired[dict[str, AttributeValueDict]]
    return_values_on_condition_check_failure: NotRequired[ReturnValuesOnConditionCheckFailurePutOrStr]

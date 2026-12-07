from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.return_values_on_condition_check_failure_update import ReturnValuesOnConditionCheckFailureUpdateOrStr


class Update(SdkBaseModel):
    key: dict[str, AttributeValue] = Field(alias="Key")
    """The primary key of the item to be updated. Each element consists of an attribute name and a value for that
    attribute."""

    update_expression: str = Field(alias="UpdateExpression")
    """An expression that defines one or more attributes to be updated, the action to be performed on them, and new
    value(s) for them."""

    table_name: str = Field(alias="TableName")
    """Name of the table for the UpdateItem request. You can also provide the Amazon Resource Name (ARN) of the table in
    this parameter."""

    condition_expression: Optional[str] = Field(default=UNSET, alias="ConditionExpression")
    """A condition that must be satisfied in order for a conditional update to succeed."""

    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in an expression."""

    expression_attribute_values: Optional[dict[str, AttributeValue]] = Field(
        default=UNSET, alias="ExpressionAttributeValues"
    )
    """One or more values that can be substituted in an expression."""

    return_values_on_condition_check_failure: Optional[ReturnValuesOnConditionCheckFailureUpdateOrStr] = Field(
        default=UNSET, alias="ReturnValuesOnConditionCheckFailure"
    )
    """Use ReturnValuesOnConditionCheckFailure to get the item attributes if the Update condition fails. For
    ReturnValuesOnConditionCheckFailure, the valid values are: NONE and ALL_OLD."""


class UpdateDict(TypedDict):
    key: dict[str, AttributeValueDict]
    update_expression: str
    table_name: str
    condition_expression: NotRequired[str]
    expression_attribute_names: NotRequired[dict[str, str]]
    expression_attribute_values: NotRequired[dict[str, AttributeValueDict]]
    return_values_on_condition_check_failure: NotRequired[ReturnValuesOnConditionCheckFailureUpdateOrStr]

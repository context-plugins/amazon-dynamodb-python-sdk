from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class FilterSpecification(SdkBaseModel):
    filter_expression: Optional[str] = Field(default=UNSET, alias="FilterExpression")
    """A condition that filters which items are included in the export. This parameter uses the same syntax as
    FilterExpression in Query and Scan. If you don't provide KeyConditionExpression, this expression can also reference
    key attributes. If you don't specify this parameter, all items are included in the export."""

    projection_expression: Optional[str] = Field(default=UNSET, alias="ProjectionExpression")
    """The attributes you want to retrieve for items included in the export. Separate attribute names in the expression
    with commas. If you don't specify this parameter, all attributes are returned."""

    key_condition_expression: Optional[str] = Field(default=UNSET, alias="KeyConditionExpression")
    """A condition expression that filters items by key values. The expression must test equality on a single partition
    key value and can optionally compare a sort key value. This parameter uses the same syntax as KeyConditionExpression
    in Query. When you provide this parameter, FilterExpression can only reference non-key attributes. If you don't
    specify this parameter, all items are eligible for export."""

    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in an expression. For more information, see Expression
    Attribute Names in the Amazon DynamoDB Developer Guide."""

    expression_attribute_values: Optional[dict[str, AttributeValue]] = Field(
        default=UNSET, alias="ExpressionAttributeValues"
    )
    """One or more values that can be substituted in an expression. For more information, see Expression Attribute
    Values in the Amazon DynamoDB Developer Guide."""


class FilterSpecificationDict(TypedDict):
    filter_expression: NotRequired[str]
    projection_expression: NotRequired[str]
    key_condition_expression: NotRequired[str]
    expression_attribute_names: NotRequired[dict[str, str]]
    expression_attribute_values: NotRequired[dict[str, AttributeValueDict]]

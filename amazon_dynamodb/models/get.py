from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class Get(SdkBaseModel):
    key: dict[str, AttributeValue] = Field(alias="Key")
    """A map of attribute names to AttributeValue objects that specifies the primary key of the item to retrieve."""

    table_name: str = Field(alias="TableName")
    """The name of the table from which to retrieve the specified item. You can also provide the Amazon Resource Name
    (ARN) of the table in this parameter."""

    projection_expression: Optional[str] = Field(default=UNSET, alias="ProjectionExpression")
    """A string that identifies one or more attributes of the specified item to retrieve from the table. The attributes
    in the expression must be separated by commas. If no attribute names are specified, then all attributes of the
    specified item are returned. If any of the requested attributes are not found, they do not appear in the result."""

    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in the ProjectionExpression parameter."""


class GetDict(TypedDict):
    key: dict[str, AttributeValueDict]
    table_name: str
    projection_expression: NotRequired[str]
    expression_attribute_names: NotRequired[dict[str, str]]

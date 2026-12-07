from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class KeysAndAttributes(SdkBaseModel):
    keys: list[AttributeValue] = Field(alias="Keys")
    """The primary key attribute values that define the items and the attributes associated with the items."""

    attributes_to_get: Optional[list[str]] = Field(default=UNSET, alias="AttributesToGet")
    """This is a legacy parameter. Use ProjectionExpression instead. For more information, see Legacy Conditional
    Parameters in the Amazon DynamoDB Developer Guide."""

    consistent_read: Optional[bool] = Field(default=UNSET, alias="ConsistentRead")
    """The consistency of a read operation. If set to true, then a strongly consistent read is used; otherwise, an
    eventually consistent read is used."""

    projection_expression: Optional[str] = Field(default=UNSET, alias="ProjectionExpression")
    """A string that identifies one or more attributes to retrieve from the table. These attributes can include scalars,
    sets, or elements of a JSON document. The attributes in the ProjectionExpression must be separated by commas. If no
    attribute names are specified, then all attributes will be returned. If any of the requested attributes are not
    found, they will not appear in the result. For more information, see Accessing Item Attributes in the Amazon
    DynamoDB Developer Guide."""

    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in an expression. The following are some use cases for using
    ExpressionAttributeNames: To access an attribute whose name conflicts with a DynamoDB reserved word. To create a
    placeholder for repeating occurrences of an attribute name in an expression. To prevent special characters in an
    attribute name from being misinterpreted in an expression. Use the # character in an expression to dereference an
    attribute name. For example, consider the following attribute name: Percentile The name of this attribute conflicts
    with a reserved word, so it can"""


class KeysAndAttributesDict(TypedDict):
    keys: list[AttributeValueDict]
    attributes_to_get: NotRequired[list[str]]
    consistent_read: NotRequired[bool]
    projection_expression: NotRequired[str]
    expression_attribute_names: NotRequired[dict[str, str]]

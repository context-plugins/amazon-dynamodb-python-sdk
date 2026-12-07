from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.return_consumed_capacity import ReturnConsumedCapacityOrStr


class GetItemInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table containing the requested item. You can also provide the Amazon Resource Name (ARN) of the
    table in this parameter."""

    key: dict[str, AttributeValue] = Field(alias="Key")
    """A map of attribute names to AttributeValue objects, representing the primary key of the item to retrieve. For the
    primary key, you must provide all of the attributes. For example, with a simple primary key, you only need to
    provide a value for the partition key. For a composite primary key, you must provide values for both the partition
    key and the sort key."""

    attributes_to_get: Optional[list[str]] = Field(default=UNSET, alias="AttributesToGet")
    """This is a legacy parameter. Use ProjectionExpression instead. For more information, see AttributesToGet in the
    Amazon DynamoDB Developer Guide."""

    consistent_read: Optional[bool] = Field(default=UNSET, alias="ConsistentRead")
    """Determines the read consistency model: If set to true, then the operation uses strongly consistent reads;
    otherwise, the operation uses eventually consistent reads."""

    return_consumed_capacity: Optional[ReturnConsumedCapacityOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    projection_expression: Optional[str] = Field(default=UNSET, alias="ProjectionExpression")
    """A string that identifies one or more attributes to retrieve from the table. These attributes can include scalars,
    sets, or elements of a JSON document. The attributes in the expression must be separated by commas. If no attribute
    names are specified, then all attributes are returned. If any of the requested attributes are not found, they do not
    appear in the result. For more information, see Specifying Item Attributes in the Amazon DynamoDB Developer
    Guide."""

    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in an expression. The following are some use cases for using
    ExpressionAttributeNames: To access an attribute whose name conflicts with a DynamoDB reserved word. To create a
    placeholder for repeating occurrences of an attribute name in an expression. To prevent special characters in an
    attribute name from being misinterpreted in an expression. Use the # character in an expression to dereference an
    attribute name. For example, consider the following attribute name: Percentile The name of this attribute conflicts
    with a reserved word, so it can"""


class GetItemInputDict(TypedDict):
    table_name: str
    key: dict[str, AttributeValueDict]
    attributes_to_get: NotRequired[list[str]]
    consistent_read: NotRequired[bool]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityOrStr]
    projection_expression: NotRequired[str]
    expression_attribute_names: NotRequired[dict[str, str]]

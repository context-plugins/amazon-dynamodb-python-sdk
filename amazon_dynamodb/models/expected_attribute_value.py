from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.comparison_operator_amazon_dynamo_db_items_api import ComparisonOperatorAmazonDynamoDbItemsApiOrStr


class ExpectedAttributeValue(SdkBaseModel):
    value: Optional[AttributeValue] = Field(default=UNSET, alias="Value")
    """Exactly one member is set."""

    exists: Optional[bool] = Field(default=UNSET, alias="Exists")
    """Causes DynamoDB to evaluate the value before attempting a conditional operation: If Exists is true, DynamoDB will
    check to see if that attribute value already exists in the table. If it is found, then the operation succeeds. If it
    is not found, the operation fails with a ConditionCheckFailedException. If Exists is false, DynamoDB assumes that
    the attribute value does not exist in the table. If in fact the value does not exist, then the assumption is valid
    and the operation succeeds. If the value is found, despite the assumption that it does not exist, the operation
    fails with a ConditionCheckF"""

    comparison_operator: Optional[ComparisonOperatorAmazonDynamoDbItemsApiOrStr] = Field(
        default=UNSET, alias="ComparisonOperator"
    )
    """A comparator for evaluating attributes in the AttributeValueList. For example, equals, greater than, less than,
    etc. The following comparison operators are available: EQ | NE | LE | LT | GE | GT | NOT_NULL | NULL | CONTAINS |
    NOT_CONTAINS | BEGINS_WITH | IN | BETWEEN The following are descriptions of each comparison operator. EQ : Equal. EQ
    is supported for all data types, including lists and maps. AttributeValueList can contain only one AttributeValue
    element of type String, Number, Binary, String Set, Number Set, or Binary Set. If an item contains an AttributeValue
    element of a different typ"""

    attribute_value_list: Optional[list[AttributeValue]] = Field(default=UNSET, alias="AttributeValueList")
    """One or more values to evaluate against the supplied attribute. The number of values in the list depends on the
    ComparisonOperator being used. For type Number, value comparisons are numeric. String value comparisons for greater
    than, equals, or less than are based on ASCII character code values. For example, a is greater than A, and a is
    greater than B. For a list of code values, see http://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters. For
    Binary, DynamoDB treats each byte of the binary data as unsigned when it compares binary values. For information on
    specifying data types in JSON,"""


class ExpectedAttributeValueDict(TypedDict):
    value: NotRequired[AttributeValueDict]
    exists: NotRequired[bool]
    comparison_operator: NotRequired[ComparisonOperatorAmazonDynamoDbItemsApiOrStr]
    attribute_value_list: NotRequired[list[AttributeValueDict]]

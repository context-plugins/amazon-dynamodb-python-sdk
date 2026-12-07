from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.comparison_operator import ComparisonOperatorOrStr


class Condition(SdkBaseModel):
    attribute_value_list: Optional[list[AttributeValue]] = Field(default=UNSET, alias="AttributeValueList")
    """One or more values to evaluate against the supplied attribute. The number of values in the list depends on the
    ComparisonOperator being used. For type Number, value comparisons are numeric. String value comparisons for greater
    than, equals, or less than are based on ASCII character code values. For example, a is greater than A, and a is
    greater than B. For a list of code values, see http://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters. For
    Binary, DynamoDB treats each byte of the binary data as unsigned when it compares binary values."""

    comparison_operator: ComparisonOperatorOrStr = Field(alias="ComparisonOperator")
    """A comparator for evaluating attributes. For example, equals, greater than, less than, etc. The following
    comparison operators are available: EQ | NE | LE | LT | GE | GT | NOT_NULL | NULL | CONTAINS | NOT_CONTAINS |
    BEGINS_WITH | IN | BETWEEN The following are descriptions of each comparison operator. EQ : Equal. EQ is supported
    for all data types, including lists and maps. AttributeValueList can contain only one AttributeValue element of type
    String, Number, Binary, String Set, Number Set, or Binary Set. If an item contains an AttributeValue element of a
    different type than the one provided in"""


class ConditionDict(TypedDict):
    attribute_value_list: NotRequired[list[AttributeValueDict]]
    comparison_operator: ComparisonOperatorOrStr

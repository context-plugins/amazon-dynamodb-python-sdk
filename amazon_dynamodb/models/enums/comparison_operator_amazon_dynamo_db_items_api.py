from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorAmazonDynamoDbItemsApi(str, Enum):
    """A comparator for evaluating attributes in the AttributeValueList. For example, equals, greater than, less than,
    etc. The following comparison operators are available: EQ | NE | LE | LT | GE | GT | NOT_NULL | NULL | CONTAINS |
    NOT_CONTAINS | BEGINS_WITH | IN | BETWEEN The following are descriptions of each comparison operator. EQ : Equal. EQ
    is supported for all data types, including lists and maps. AttributeValueList can contain only one AttributeValue
    element of type String, Number, Binary, String Set, Number Set, or Binary Set. If an item contains an AttributeValue
    element of a different typ"""

    EQ = "EQ"
    NE = "NE"
    IN = "IN"
    LE = "LE"
    LT = "LT"
    GE = "GE"
    GT = "GT"
    BETWEEN = "BETWEEN"
    NOT_NULL = "NOT_NULL"
    NULL = "NULL"
    CONTAINS = "CONTAINS"
    NOT_CONTAINS = "NOT_CONTAINS"
    BEGINS_WITH = "BEGINS_WITH"

    __str__ = str.__str__


ComparisonOperatorAmazonDynamoDbItemsApiOrStr: TypeAlias = Annotated[
    ComparisonOperatorAmazonDynamoDbItemsApi | str, open_enum_validator(ComparisonOperatorAmazonDynamoDbItemsApi)
]

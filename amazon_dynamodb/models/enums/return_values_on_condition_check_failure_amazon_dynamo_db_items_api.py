from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnValuesOnConditionCheckFailureAmazonDynamoDbItemsApi(str, Enum):
    """An optional parameter that returns the item attributes for a DeleteItem operation that failed a condition check.
    There is no additional cost associated with requesting a return value aside from the small network and processing
    overhead of receiving a larger response. No read capacity units are consumed."""

    ALL_OLD = "ALL_OLD"
    NONE = "NONE"

    __str__ = str.__str__


ReturnValuesOnConditionCheckFailureAmazonDynamoDbItemsApiOrStr: TypeAlias = Annotated[
    ReturnValuesOnConditionCheckFailureAmazonDynamoDbItemsApi | str,
    open_enum_validator(ReturnValuesOnConditionCheckFailureAmazonDynamoDbItemsApi),
]

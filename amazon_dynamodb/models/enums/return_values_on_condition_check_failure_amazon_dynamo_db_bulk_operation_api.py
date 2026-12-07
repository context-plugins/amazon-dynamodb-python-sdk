from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnValuesOnConditionCheckFailureAmazonDynamoDbBulkOperationApi(str, Enum):
    """Use ReturnValuesOnConditionCheckFailure to get the item attributes if the ConditionCheck condition fails. For
    ReturnValuesOnConditionCheckFailure, the valid values are: NONE and ALL_OLD."""

    ALL_OLD = "ALL_OLD"
    NONE = "NONE"

    __str__ = str.__str__


ReturnValuesOnConditionCheckFailureAmazonDynamoDbBulkOperationApiOrStr: TypeAlias = Annotated[
    ReturnValuesOnConditionCheckFailureAmazonDynamoDbBulkOperationApi | str,
    open_enum_validator(ReturnValuesOnConditionCheckFailureAmazonDynamoDbBulkOperationApi),
]

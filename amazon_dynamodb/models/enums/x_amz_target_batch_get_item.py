from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetItem(str, Enum):
    DYNAMO_DB_20120810_BATCH_GET_ITEM = "DynamoDB_20120810.BatchGetItem"

    __str__ = str.__str__


XAmzTargetBatchGetItemOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetItem | str, open_enum_validator(XAmzTargetBatchGetItem)
]

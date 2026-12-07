from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchWriteItem(str, Enum):
    DYNAMO_DB_20120810_BATCH_WRITE_ITEM = "DynamoDB_20120810.BatchWriteItem"

    __str__ = str.__str__


XAmzTargetBatchWriteItemOrStr: TypeAlias = Annotated[
    XAmzTargetBatchWriteItem | str, open_enum_validator(XAmzTargetBatchWriteItem)
]

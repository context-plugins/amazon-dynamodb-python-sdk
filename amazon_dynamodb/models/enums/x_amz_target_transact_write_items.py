from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTransactWriteItems(str, Enum):
    DYNAMO_DB_20120810_TRANSACT_WRITE_ITEMS = "DynamoDB_20120810.TransactWriteItems"

    __str__ = str.__str__


XAmzTargetTransactWriteItemsOrStr: TypeAlias = Annotated[
    XAmzTargetTransactWriteItems | str, open_enum_validator(XAmzTargetTransactWriteItems)
]

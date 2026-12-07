from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTransactGetItems(str, Enum):
    DYNAMO_DB_20120810_TRANSACT_GET_ITEMS = "DynamoDB_20120810.TransactGetItems"

    __str__ = str.__str__


XAmzTargetTransactGetItemsOrStr: TypeAlias = Annotated[
    XAmzTargetTransactGetItems | str, open_enum_validator(XAmzTargetTransactGetItems)
]

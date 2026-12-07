from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBulkOperations(str, Enum):
    DYNAMO_DB_20120810_LIST_BULK_OPERATIONS = "DynamoDB_20120810.ListBulkOperations"

    __str__ = str.__str__


XAmzTargetListBulkOperationsOrStr: TypeAlias = Annotated[
    XAmzTargetListBulkOperations | str, open_enum_validator(XAmzTargetListBulkOperations)
]

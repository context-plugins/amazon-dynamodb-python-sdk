from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBulkOperation(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_BULK_OPERATION = "DynamoDB_20120810.DescribeBulkOperation"

    __str__ = str.__str__


XAmzTargetDescribeBulkOperationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBulkOperation | str, open_enum_validator(XAmzTargetDescribeBulkOperation)
]

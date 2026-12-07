from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGlobalTable(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_GLOBAL_TABLE = "DynamoDB_20120810.DescribeGlobalTable"

    __str__ = str.__str__


XAmzTargetDescribeGlobalTableOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGlobalTable | str, open_enum_validator(XAmzTargetDescribeGlobalTable)
]

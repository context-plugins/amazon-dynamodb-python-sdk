from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTable(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_TABLE = "DynamoDB_20120810.DescribeTable"

    __str__ = str.__str__


XAmzTargetDescribeTableOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTable | str, open_enum_validator(XAmzTargetDescribeTable)
]

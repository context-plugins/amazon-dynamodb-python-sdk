from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTable(str, Enum):
    DYNAMO_DB_20120810_DELETE_TABLE = "DynamoDB_20120810.DeleteTable"

    __str__ = str.__str__


XAmzTargetDeleteTableOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTable | str, open_enum_validator(XAmzTargetDeleteTable)
]

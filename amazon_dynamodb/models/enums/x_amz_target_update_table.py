from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTable(str, Enum):
    DYNAMO_DB_20120810_UPDATE_TABLE = "DynamoDB_20120810.UpdateTable"

    __str__ = str.__str__


XAmzTargetUpdateTableOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTable | str, open_enum_validator(XAmzTargetUpdateTable)
]

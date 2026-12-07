from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateGlobalTable(str, Enum):
    DYNAMO_DB_20120810_UPDATE_GLOBAL_TABLE = "DynamoDB_20120810.UpdateGlobalTable"

    __str__ = str.__str__


XAmzTargetUpdateGlobalTableOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateGlobalTable | str, open_enum_validator(XAmzTargetUpdateGlobalTable)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRestoreTableToPointInTime(str, Enum):
    DYNAMO_DB_20120810_RESTORE_TABLE_TO_POINT_IN_TIME = "DynamoDB_20120810.RestoreTableToPointInTime"

    __str__ = str.__str__


XAmzTargetRestoreTableToPointInTimeOrStr: TypeAlias = Annotated[
    XAmzTargetRestoreTableToPointInTime | str, open_enum_validator(XAmzTargetRestoreTableToPointInTime)
]

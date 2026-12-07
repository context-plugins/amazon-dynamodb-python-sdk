from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportTableToPointInTime(str, Enum):
    DYNAMO_DB_20120810_EXPORT_TABLE_TO_POINT_IN_TIME = "DynamoDB_20120810.ExportTableToPointInTime"

    __str__ = str.__str__


XAmzTargetExportTableToPointInTimeOrStr: TypeAlias = Annotated[
    XAmzTargetExportTableToPointInTime | str, open_enum_validator(XAmzTargetExportTableToPointInTime)
]

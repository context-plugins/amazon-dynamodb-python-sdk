from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContinuousBackups(str, Enum):
    DYNAMO_DB_20120810_UPDATE_CONTINUOUS_BACKUPS = "DynamoDB_20120810.UpdateContinuousBackups"

    __str__ = str.__str__


XAmzTargetUpdateContinuousBackupsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContinuousBackups | str, open_enum_validator(XAmzTargetUpdateContinuousBackups)
]

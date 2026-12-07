from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateGlobalTableSettings(str, Enum):
    DYNAMO_DB_20120810_UPDATE_GLOBAL_TABLE_SETTINGS = "DynamoDB_20120810.UpdateGlobalTableSettings"

    __str__ = str.__str__


XAmzTargetUpdateGlobalTableSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateGlobalTableSettings | str, open_enum_validator(XAmzTargetUpdateGlobalTableSettings)
]

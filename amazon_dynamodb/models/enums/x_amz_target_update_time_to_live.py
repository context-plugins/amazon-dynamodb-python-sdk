from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTimeToLive(str, Enum):
    DYNAMO_DB_20120810_UPDATE_TIME_TO_LIVE = "DynamoDB_20120810.UpdateTimeToLive"

    __str__ = str.__str__


XAmzTargetUpdateTimeToLiveOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTimeToLive | str, open_enum_validator(XAmzTargetUpdateTimeToLive)
]

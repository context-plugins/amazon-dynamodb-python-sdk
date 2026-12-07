from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateKinesisStreamingDestination(str, Enum):
    DYNAMO_DB_20120810_UPDATE_KINESIS_STREAMING_DESTINATION = "DynamoDB_20120810.UpdateKinesisStreamingDestination"

    __str__ = str.__str__


XAmzTargetUpdateKinesisStreamingDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateKinesisStreamingDestination | str, open_enum_validator(XAmzTargetUpdateKinesisStreamingDestination)
]

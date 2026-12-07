from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableKinesisStreamingDestination(str, Enum):
    DYNAMO_DB_20120810_ENABLE_KINESIS_STREAMING_DESTINATION = "DynamoDB_20120810.EnableKinesisStreamingDestination"

    __str__ = str.__str__


XAmzTargetEnableKinesisStreamingDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetEnableKinesisStreamingDestination | str, open_enum_validator(XAmzTargetEnableKinesisStreamingDestination)
]

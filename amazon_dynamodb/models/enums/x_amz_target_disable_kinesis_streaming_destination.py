from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableKinesisStreamingDestination(str, Enum):
    DYNAMO_DB_20120810_DISABLE_KINESIS_STREAMING_DESTINATION = "DynamoDB_20120810.DisableKinesisStreamingDestination"

    __str__ = str.__str__


XAmzTargetDisableKinesisStreamingDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetDisableKinesisStreamingDestination | str,
    open_enum_validator(XAmzTargetDisableKinesisStreamingDestination),
]

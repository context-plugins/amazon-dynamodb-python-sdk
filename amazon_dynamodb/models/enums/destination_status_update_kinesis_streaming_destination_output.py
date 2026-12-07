from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationStatusUpdateKinesisStreamingDestinationOutput(str, Enum):
    """The status of the attempt to update the Kinesis streaming destination output."""

    ENABLING = "ENABLING"
    ACTIVE = "ACTIVE"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"
    ENABLE_FAILED = "ENABLE_FAILED"
    UPDATING = "UPDATING"

    __str__ = str.__str__


DestinationStatusUpdateKinesisStreamingDestinationOutputOrStr: TypeAlias = Annotated[
    DestinationStatusUpdateKinesisStreamingDestinationOutput | str,
    open_enum_validator(DestinationStatusUpdateKinesisStreamingDestinationOutput),
]

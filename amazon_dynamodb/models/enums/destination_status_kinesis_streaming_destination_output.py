from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationStatusKinesisStreamingDestinationOutput(str, Enum):
    """The current status of the replication."""

    ENABLING = "ENABLING"
    ACTIVE = "ACTIVE"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"
    ENABLE_FAILED = "ENABLE_FAILED"
    UPDATING = "UPDATING"

    __str__ = str.__str__


DestinationStatusKinesisStreamingDestinationOutputOrStr: TypeAlias = Annotated[
    DestinationStatusKinesisStreamingDestinationOutput | str,
    open_enum_validator(DestinationStatusKinesisStreamingDestinationOutput),
]

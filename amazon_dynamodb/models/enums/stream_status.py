from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamStatus(str, Enum):
    """Indicates the current status of the stream: ENABLING - Streams is currently being enabled on the DynamoDB table.
    ENABLED - the stream is enabled. DISABLING - Streams is currently being disabled on the DynamoDB table. DISABLED -
    the stream is disabled."""

    ENABLING = "ENABLING"
    ENABLED = "ENABLED"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StreamStatusOrStr: TypeAlias = Annotated[StreamStatus | str, open_enum_validator(StreamStatus)]

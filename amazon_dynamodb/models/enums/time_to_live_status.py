from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeToLiveStatus(str, Enum):
    """The TTL status for the table."""

    ENABLING = "ENABLING"
    DISABLING = "DISABLING"
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


TimeToLiveStatusOrStr: TypeAlias = Annotated[TimeToLiveStatus | str, open_enum_validator(TimeToLiveStatus)]

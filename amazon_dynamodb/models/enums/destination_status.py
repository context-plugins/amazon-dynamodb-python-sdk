from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationStatus(str, Enum):
    """The current status of replication."""

    ENABLING = "ENABLING"
    ACTIVE = "ACTIVE"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"
    ENABLE_FAILED = "ENABLE_FAILED"
    UPDATING = "UPDATING"

    __str__ = str.__str__


DestinationStatusOrStr: TypeAlias = Annotated[DestinationStatus | str, open_enum_validator(DestinationStatus)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSseDescription(str, Enum):
    """Represents the current state of server-side encryption. The only supported values are: ENABLED - Server-side
    encryption is enabled. UPDATING - Server-side encryption is being updated."""

    ENABLING = "ENABLING"
    ENABLED = "ENABLED"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StatusSseDescriptionOrStr: TypeAlias = Annotated[StatusSseDescription | str, open_enum_validator(StatusSseDescription)]

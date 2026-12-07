from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WitnessStatus(str, Enum):
    """The current status of the witness Region in the MRSC global table."""

    CREATING = "CREATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


WitnessStatusOrStr: TypeAlias = Annotated[WitnessStatus | str, open_enum_validator(WitnessStatus)]

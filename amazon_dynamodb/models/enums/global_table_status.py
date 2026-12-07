from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GlobalTableStatus(str, Enum):
    """The current state of the global table: CREATING - The global table is being created. UPDATING - The global table
    is being updated. DELETING - The global table is being deleted. ACTIVE - The global table is ready for use."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


GlobalTableStatusOrStr: TypeAlias = Annotated[GlobalTableStatus | str, open_enum_validator(GlobalTableStatus)]

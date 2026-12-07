from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexStatus(str, Enum):
    """The current state of the global secondary index: CREATING - The index is being created. UPDATING - The index is
    being updated. DELETING - The index is being deleted. ACTIVE - The index is ready for use."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


IndexStatusOrStr: TypeAlias = Annotated[IndexStatus | str, open_enum_validator(IndexStatus)]

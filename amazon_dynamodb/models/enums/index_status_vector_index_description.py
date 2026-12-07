from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexStatusVectorIndexDescription(str, Enum):
    """The current state of the vector index: CREATING - The index is being created. ACTIVE - The index is ready for
    use. DELETING - The index is being deleted."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


IndexStatusVectorIndexDescriptionOrStr: TypeAlias = Annotated[
    IndexStatusVectorIndexDescription | str, open_enum_validator(IndexStatusVectorIndexDescription)
]

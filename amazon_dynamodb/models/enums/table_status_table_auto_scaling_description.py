from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TableStatusTableAutoScalingDescription(str, Enum):
    """The current state of the table: CREATING - The table is being created. UPDATING - The table is being updated.
    DELETING - The table is being deleted. ACTIVE - The table is ready for use."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    INACCESSIBLE_ENCRYPTION_CREDENTIALS = "INACCESSIBLE_ENCRYPTION_CREDENTIALS"
    ARCHIVING = "ARCHIVING"
    ARCHIVED = "ARCHIVED"
    REPLICATION_NOT_AUTHORIZED = "REPLICATION_NOT_AUTHORIZED"

    __str__ = str.__str__


TableStatusTableAutoScalingDescriptionOrStr: TypeAlias = Annotated[
    TableStatusTableAutoScalingDescription | str, open_enum_validator(TableStatusTableAutoScalingDescription)
]

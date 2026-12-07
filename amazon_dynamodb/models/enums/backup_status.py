from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BackupStatus(str, Enum):
    """Backup can be in one of the following states: CREATING, ACTIVE, DELETED."""

    CREATING = "CREATING"
    DELETED = "DELETED"
    AVAILABLE = "AVAILABLE"

    __str__ = str.__str__


BackupStatusOrStr: TypeAlias = Annotated[BackupStatus | str, open_enum_validator(BackupStatus)]

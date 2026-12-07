from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BackupType(str, Enum):
    """BackupType: USER - You create and manage these using the on-demand backup feature. SYSTEM - If you delete a table
    with point-in-time recovery enabled, a SYSTEM backup is automatically created and is retained for 35 days (at no
    additional cost). System backups allow you to restore the deleted table to the state it was in just before the point
    of deletion. AWS_BACKUP - On-demand backup created by you from Backup service."""

    USER = "USER"
    SYSTEM = "SYSTEM"
    AWS_BACKUP = "AWS_BACKUP"

    __str__ = str.__str__


BackupTypeOrStr: TypeAlias = Annotated[BackupType | str, open_enum_validator(BackupType)]

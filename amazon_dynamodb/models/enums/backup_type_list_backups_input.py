from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BackupTypeListBackupsInput(str, Enum):
    """The backups from the table specified by BackupType are listed. Where BackupType can be: USER - On-demand backup
    created by you. (The default setting if no other backup types are specified.) SYSTEM - On-demand backup
    automatically created by DynamoDB. ALL - All types of on-demand backups (USER and SYSTEM)."""

    USER = "USER"
    SYSTEM = "SYSTEM"
    AWS_BACKUP = "AWS_BACKUP"
    ALL = "ALL"

    __str__ = str.__str__


BackupTypeListBackupsInputOrStr: TypeAlias = Annotated[
    BackupTypeListBackupsInput | str, open_enum_validator(BackupTypeListBackupsInput)
]

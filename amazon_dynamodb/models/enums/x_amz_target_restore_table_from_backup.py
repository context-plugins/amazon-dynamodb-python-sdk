from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRestoreTableFromBackup(str, Enum):
    DYNAMO_DB_20120810_RESTORE_TABLE_FROM_BACKUP = "DynamoDB_20120810.RestoreTableFromBackup"

    __str__ = str.__str__


XAmzTargetRestoreTableFromBackupOrStr: TypeAlias = Annotated[
    XAmzTargetRestoreTableFromBackup | str, open_enum_validator(XAmzTargetRestoreTableFromBackup)
]

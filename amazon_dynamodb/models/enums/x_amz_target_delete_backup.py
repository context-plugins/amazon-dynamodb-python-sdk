from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBackup(str, Enum):
    DYNAMO_DB_20120810_DELETE_BACKUP = "DynamoDB_20120810.DeleteBackup"

    __str__ = str.__str__


XAmzTargetDeleteBackupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBackup | str, open_enum_validator(XAmzTargetDeleteBackup)
]

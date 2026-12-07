from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBackups(str, Enum):
    DYNAMO_DB_20120810_LIST_BACKUPS = "DynamoDB_20120810.ListBackups"

    __str__ = str.__str__


XAmzTargetListBackupsOrStr: TypeAlias = Annotated[
    XAmzTargetListBackups | str, open_enum_validator(XAmzTargetListBackups)
]

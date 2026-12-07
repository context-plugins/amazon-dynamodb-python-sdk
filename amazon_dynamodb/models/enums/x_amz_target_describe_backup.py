from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBackup(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_BACKUP = "DynamoDB_20120810.DescribeBackup"

    __str__ = str.__str__


XAmzTargetDescribeBackupOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBackup | str, open_enum_validator(XAmzTargetDescribeBackup)
]

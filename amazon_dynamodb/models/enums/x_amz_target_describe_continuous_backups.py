from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeContinuousBackups(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_CONTINUOUS_BACKUPS = "DynamoDB_20120810.DescribeContinuousBackups"

    __str__ = str.__str__


XAmzTargetDescribeContinuousBackupsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeContinuousBackups | str, open_enum_validator(XAmzTargetDescribeContinuousBackups)
]

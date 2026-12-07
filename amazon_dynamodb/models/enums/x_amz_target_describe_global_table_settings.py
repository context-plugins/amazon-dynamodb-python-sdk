from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGlobalTableSettings(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_GLOBAL_TABLE_SETTINGS = "DynamoDB_20120810.DescribeGlobalTableSettings"

    __str__ = str.__str__


XAmzTargetDescribeGlobalTableSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGlobalTableSettings | str, open_enum_validator(XAmzTargetDescribeGlobalTableSettings)
]

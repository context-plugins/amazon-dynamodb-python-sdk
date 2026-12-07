from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeImport(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_IMPORT = "DynamoDB_20120810.DescribeImport"

    __str__ = str.__str__


XAmzTargetDescribeImportOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeImport | str, open_enum_validator(XAmzTargetDescribeImport)
]

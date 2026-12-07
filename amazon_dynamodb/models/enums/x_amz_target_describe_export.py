from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeExport(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_EXPORT = "DynamoDB_20120810.DescribeExport"

    __str__ = str.__str__


XAmzTargetDescribeExportOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeExport | str, open_enum_validator(XAmzTargetDescribeExport)
]

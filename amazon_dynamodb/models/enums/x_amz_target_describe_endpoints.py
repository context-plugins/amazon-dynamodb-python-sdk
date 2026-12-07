from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEndpoints(str, Enum):
    DYNAMO_DB_20120810_DESCRIBE_ENDPOINTS = "DynamoDB_20120810.DescribeEndpoints"

    __str__ = str.__str__


XAmzTargetDescribeEndpointsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEndpoints | str, open_enum_validator(XAmzTargetDescribeEndpoints)
]

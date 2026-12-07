from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeStream(str, Enum):
    DYNAMO_DB_STREAMS_20120810_DESCRIBE_STREAM = "DynamoDBStreams_20120810.DescribeStream"

    __str__ = str.__str__


XAmzTargetDescribeStreamOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeStream | str, open_enum_validator(XAmzTargetDescribeStream)
]

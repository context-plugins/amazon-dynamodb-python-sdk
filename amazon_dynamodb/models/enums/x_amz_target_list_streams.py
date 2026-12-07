from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListStreams(str, Enum):
    DYNAMO_DB_STREAMS_20120810_LIST_STREAMS = "DynamoDBStreams_20120810.ListStreams"

    __str__ = str.__str__


XAmzTargetListStreamsOrStr: TypeAlias = Annotated[
    XAmzTargetListStreams | str, open_enum_validator(XAmzTargetListStreams)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetShardIterator(str, Enum):
    DYNAMO_DB_STREAMS_20120810_GET_SHARD_ITERATOR = "DynamoDBStreams_20120810.GetShardIterator"

    __str__ = str.__str__


XAmzTargetGetShardIteratorOrStr: TypeAlias = Annotated[
    XAmzTargetGetShardIterator | str, open_enum_validator(XAmzTargetGetShardIterator)
]

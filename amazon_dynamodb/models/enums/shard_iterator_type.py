from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShardIteratorType(str, Enum):
    """Determines how the shard iterator is used to start reading stream records from the shard: AT_SEQUENCE_NUMBER -
    Start reading exactly from the position denoted by a specific sequence number. AFTER_SEQUENCE_NUMBER - Start reading
    right after the position denoted by a specific sequence number. TRIM_HORIZON - Start reading at the last (untrimmed)
    stream record, which is the oldest record in the shard. In DynamoDB Streams, there is a 24 hour limit on data
    retention. Stream records whose age exceeds this limit are subject to removal (trimming) from the stream. LATEST -
    Start reading just after the m"""

    TRIM_HORIZON = "TRIM_HORIZON"
    LATEST = "LATEST"
    AT_SEQUENCE_NUMBER = "AT_SEQUENCE_NUMBER"
    AFTER_SEQUENCE_NUMBER = "AFTER_SEQUENCE_NUMBER"
    AT_TIMESTAMP = "AT_TIMESTAMP"

    __str__ = str.__str__


ShardIteratorTypeOrStr: TypeAlias = Annotated[ShardIteratorType | str, open_enum_validator(ShardIteratorType)]

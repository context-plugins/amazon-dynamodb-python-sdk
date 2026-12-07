from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.shard_iterator_type import ShardIteratorTypeOrStr


class GetShardIteratorInput(SdkBaseModel):
    stream_arn: str = Field(alias="StreamArn")
    """The Amazon Resource Name (ARN) for the stream."""

    shard_id: str = Field(alias="ShardId")
    """The identifier of the shard. The iterator will be returned for this shard ID."""

    shard_iterator_type: ShardIteratorTypeOrStr = Field(alias="ShardIteratorType")
    """Determines how the shard iterator is used to start reading stream records from the shard: AT_SEQUENCE_NUMBER -
    Start reading exactly from the position denoted by a specific sequence number. AFTER_SEQUENCE_NUMBER - Start reading
    right after the position denoted by a specific sequence number. TRIM_HORIZON - Start reading at the last (untrimmed)
    stream record, which is the oldest record in the shard. In DynamoDB Streams, there is a 24 hour limit on data
    retention. Stream records whose age exceeds this limit are subject to removal (trimming) from the stream. LATEST -
    Start reading just after the m"""

    sequence_number: Optional[str] = Field(default=UNSET, alias="SequenceNumber")
    """The sequence number of a stream record in the shard from which to start reading."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The timestamp of the stream record from which to start reading. Used with shard iterator type AT_TIMESTAMP. A
    timestamp is the Unix epoch date with precision in milliseconds. For example, 1791316726.480. The iterator points to
    the first stream record whose ApproximateCreationDateTime is at or after the specified timestamp. If no record with
    that exact timestamp exists, the iterator points to the next (later) record. If the timestamp is older than the
    current trim horizon, the iterator points to the oldest untrimmed stream record (TRIM_HORIZON). If the timestamp is
    in the future, the request re"""


class GetShardIteratorInputDict(TypedDict):
    stream_arn: str
    shard_id: str
    shard_iterator_type: ShardIteratorTypeOrStr
    sequence_number: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]

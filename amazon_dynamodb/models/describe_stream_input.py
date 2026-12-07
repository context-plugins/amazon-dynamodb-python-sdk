from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .shard_filter import ShardFilter, ShardFilterDict


class DescribeStreamInput(SdkBaseModel):
    stream_arn: str = Field(alias="StreamArn")
    """The Amazon Resource Name (ARN) for the stream."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of shard objects to return. The upper limit is 100."""

    exclusive_start_shard_id: Optional[str] = Field(default=UNSET, alias="ExclusiveStartShardId")
    """The shard ID of the first item that this operation will evaluate. Use the value that was returned for
    LastEvaluatedShardId in the previous operation."""

    shard_filter: Optional[ShardFilter] = Field(default=UNSET, alias="ShardFilter")


class DescribeStreamInputDict(TypedDict):
    stream_arn: str
    limit: NotRequired[int]
    exclusive_start_shard_id: NotRequired[str]
    shard_filter: NotRequired[ShardFilterDict]

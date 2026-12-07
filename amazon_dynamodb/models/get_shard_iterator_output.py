from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetShardIteratorOutput(SdkBaseModel):
    shard_iterator: Optional[str] = Field(default=UNSET, alias="ShardIterator")
    """The position in the shard from which to start reading stream records sequentially. A shard iterator specifies
    this position using the sequence number of a stream record in a shard."""


class GetShardIteratorOutputDict(TypedDict):
    shard_iterator: NotRequired[str]

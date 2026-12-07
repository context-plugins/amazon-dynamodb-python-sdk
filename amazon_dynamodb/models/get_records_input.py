from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRecordsInput(SdkBaseModel):
    shard_iterator: str = Field(alias="ShardIterator")
    """A shard iterator that was retrieved from a previous GetShardIterator operation. This iterator can be used to
    access the stream records in this shard."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of records to return from the shard. The upper limit is 1000."""


class GetRecordsInputDict(TypedDict):
    shard_iterator: str
    limit: NotRequired[int]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record import Record, RecordDict


class GetRecordsOutput(SdkBaseModel):
    records: Optional[list[Record]] = Field(default=UNSET, alias="Records")
    """The stream records from the shard, which were retrieved using the shard iterator."""

    next_shard_iterator: Optional[str] = Field(default=UNSET, alias="NextShardIterator")
    """The next position in the shard from which to start sequentially reading stream records. If set to null, the shard
    has been closed and the requested iterator will not return any more data."""


class GetRecordsOutputDict(TypedDict):
    records: NotRequired[list[RecordDict]]
    next_shard_iterator: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sequence_number_range import SequenceNumberRange, SequenceNumberRangeDict


class Shard(SdkBaseModel):
    shard_id: Optional[str] = Field(default=UNSET, alias="ShardId")
    """The system-generated identifier for this shard."""

    sequence_number_range: Optional[SequenceNumberRange] = Field(default=UNSET, alias="SequenceNumberRange")
    parent_shard_id: Optional[str] = Field(default=UNSET, alias="ParentShardId")
    """The shard ID of the current shard's parent."""


class ShardDict(TypedDict):
    shard_id: NotRequired[str]
    sequence_number_range: NotRequired[SequenceNumberRangeDict]
    parent_shard_id: NotRequired[str]

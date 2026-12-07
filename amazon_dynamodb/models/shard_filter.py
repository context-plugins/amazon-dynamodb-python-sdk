from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class ShardFilter(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """Contains the type of filter to be applied on the DescribeStream API. Currently, the only value this parameter
    accepts is CHILD_SHARDS."""

    shard_id: Optional[str] = Field(default=UNSET, alias="ShardId")
    """Contains the shardId of the parent shard for which you are requesting child shards. Sample request:"""


class ShardFilterDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    shard_id: NotRequired[str]

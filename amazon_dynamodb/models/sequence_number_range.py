from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SequenceNumberRange(SdkBaseModel):
    starting_sequence_number: Optional[str] = Field(default=UNSET, alias="StartingSequenceNumber")
    """The first sequence number for the stream records contained within a shard. String contains numeric characters
    only."""

    ending_sequence_number: Optional[str] = Field(default=UNSET, alias="EndingSequenceNumber")
    """The last sequence number for the stream records contained within a shard. String contains numeric characters
    only."""


class SequenceNumberRangeDict(TypedDict):
    starting_sequence_number: NotRequired[str]
    ending_sequence_number: NotRequired[str]

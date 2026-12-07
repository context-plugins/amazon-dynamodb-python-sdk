from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.time_to_live_status import TimeToLiveStatusOrStr


class TimeToLiveDescription(SdkBaseModel):
    time_to_live_status: Optional[TimeToLiveStatusOrStr] = Field(default=UNSET, alias="TimeToLiveStatus")
    """The TTL status for the table."""

    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The name of the TTL attribute for items in the table."""


class TimeToLiveDescriptionDict(TypedDict):
    time_to_live_status: NotRequired[TimeToLiveStatusOrStr]
    attribute_name: NotRequired[str]

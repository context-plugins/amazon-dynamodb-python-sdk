from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict


class DescribeEventsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Provides an identifier to allow retrieval of paginated results."""

    events: Optional[list[Event]] = Field(default=UNSET, alias="Events")
    """An array of events. Each element in the array represents one event."""


class DescribeEventsResponseDict(TypedDict):
    next_token: NotRequired[str]
    events: NotRequired[list[EventDict]]

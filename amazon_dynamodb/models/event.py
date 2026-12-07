from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source_type_event import SourceTypeEventOrStr


class Event(SdkBaseModel):
    source_name: Optional[str] = Field(default=UNSET, alias="SourceName")
    """The source of the event. For example, if the event occurred at the node level, the source would be the node
    ID."""

    source_type: Optional[SourceTypeEventOrStr] = Field(default=UNSET, alias="SourceType")
    """Specifies the origin of this event - a cluster, a parameter group, a node ID, etc."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A user-defined message associated with the event."""

    date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Date")
    """The date and time when the event occurred."""


class EventDict(TypedDict):
    source_name: NotRequired[str]
    source_type: NotRequired[SourceTypeEventOrStr]
    message: NotRequired[str]
    date: NotRequired[RFC3339DateTime]

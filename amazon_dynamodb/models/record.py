from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_name import EventNameOrStr
from .identity import Identity, IdentityDict
from .stream_record import StreamRecord, StreamRecordDict


class Record(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="eventID")
    """A globally unique identifier for the event that was recorded in this stream record."""

    event_name: Optional[EventNameOrStr] = Field(default=UNSET, alias="eventName")
    """The type of data modification that was performed on the DynamoDB table: INSERT - a new item was added to the
    table. MODIFY - one or more of an existing item's attributes were modified. REMOVE - the item was deleted from the
    table"""

    event_version: Optional[str] = Field(default=UNSET, alias="eventVersion")
    """The version number of the stream record format. This number is updated whenever the structure of Record is
    modified. Client applications must not assume that eventVersion will remain at a particular value, as this number is
    subject to change at any time. In general, eventVersion will only increase as the low-level DynamoDB Streams API
    evolves."""

    event_source: Optional[str] = Field(default=UNSET, alias="eventSource")
    """The Amazon Web Services service from which the stream record originated. For DynamoDB Streams, this is
    aws:dynamodb."""

    aws_region: Optional[str] = Field(default=UNSET, alias="awsRegion")
    """The region in which the GetRecords request was received."""

    dynamodb: Optional[StreamRecord] = UNSET
    user_identity: Optional[Identity] = Field(default=UNSET, alias="userIdentity")


class RecordDict(TypedDict):
    event_id: NotRequired[str]
    event_name: NotRequired[EventNameOrStr]
    event_version: NotRequired[str]
    event_source: NotRequired[str]
    aws_region: NotRequired[str]
    dynamodb: NotRequired[StreamRecordDict]
    user_identity: NotRequired[IdentityDict]

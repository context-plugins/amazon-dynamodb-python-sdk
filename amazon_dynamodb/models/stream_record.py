from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.stream_view_type_stream_record import StreamViewTypeStreamRecordOrStr


class StreamRecord(SdkBaseModel):
    approximate_creation_date_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ApproximateCreationDateTime"
    )
    """The approximate date and time when the stream record was created, in UNIX epoch time format and rounded down to
    the closest second. Some tools and SDKs may convert this value to a different format, such as ISO 8601."""

    keys: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Keys")
    """The primary key attribute(s) for the DynamoDB item that was modified."""

    new_image: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="NewImage")
    """The item in the DynamoDB table as it appeared after it was modified."""

    old_image: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="OldImage")
    """The item in the DynamoDB table as it appeared before it was modified."""

    sequence_number: Optional[str] = Field(default=UNSET, alias="SequenceNumber")
    """The sequence number of the stream record."""

    size_bytes: Optional[int] = Field(default=UNSET, alias="SizeBytes")
    """The size of the stream record, in bytes."""

    stream_view_type: Optional[StreamViewTypeStreamRecordOrStr] = Field(default=UNSET, alias="StreamViewType")
    """The type of data from the modified DynamoDB item that was captured in this stream record: KEYS_ONLY - only the
    key attributes of the modified item. NEW_IMAGE - the entire item, as it appeared after it was modified. OLD_IMAGE -
    the entire item, as it appeared before it was modified. NEW_AND_OLD_IMAGES - both the new and the old item images of
    the item."""


class StreamRecordDict(TypedDict):
    approximate_creation_date_time: NotRequired[RFC3339DateTime]
    keys: NotRequired[dict[str, AttributeValueDict]]
    new_image: NotRequired[dict[str, AttributeValueDict]]
    old_image: NotRequired[dict[str, AttributeValueDict]]
    sequence_number: NotRequired[str]
    size_bytes: NotRequired[int]
    stream_view_type: NotRequired[StreamViewTypeStreamRecordOrStr]

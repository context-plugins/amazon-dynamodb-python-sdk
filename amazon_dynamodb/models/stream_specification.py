from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stream_view_type import StreamViewTypeOrStr


class StreamSpecification(SdkBaseModel):
    stream_enabled: bool = Field(alias="StreamEnabled")
    """Indicates whether DynamoDB Streams is enabled (true) or disabled (false) on the table."""

    stream_view_type: Optional[StreamViewTypeOrStr] = Field(default=UNSET, alias="StreamViewType")
    """When an item in the table is modified, StreamViewType determines what information is written to the stream for
    this table. Valid values for StreamViewType are: KEYS_ONLY - Only the key attributes of the modified item are
    written to the stream. NEW_IMAGE - The entire item, as it appears after it was modified, is written to the stream.
    OLD_IMAGE - The entire item, as it appeared before it was modified, is written to the stream. NEW_AND_OLD_IMAGES -
    Both the new and the old item images of the item are written to the stream."""


class StreamSpecificationDict(TypedDict):
    stream_enabled: bool
    stream_view_type: NotRequired[StreamViewTypeOrStr]

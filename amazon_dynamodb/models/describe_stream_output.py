from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_description import StreamDescription, StreamDescriptionDict


class DescribeStreamOutput(SdkBaseModel):
    stream_description: Optional[StreamDescription] = Field(default=UNSET, alias="StreamDescription")


class DescribeStreamOutputDict(TypedDict):
    stream_description: NotRequired[StreamDescriptionDict]

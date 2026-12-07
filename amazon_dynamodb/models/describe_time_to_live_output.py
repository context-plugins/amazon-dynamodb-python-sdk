from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .time_to_live_description import TimeToLiveDescription, TimeToLiveDescriptionDict


class DescribeTimeToLiveOutput(SdkBaseModel):
    time_to_live_description: Optional[TimeToLiveDescription] = Field(default=UNSET, alias="TimeToLiveDescription")


class DescribeTimeToLiveOutputDict(TypedDict):
    time_to_live_description: NotRequired[TimeToLiveDescriptionDict]

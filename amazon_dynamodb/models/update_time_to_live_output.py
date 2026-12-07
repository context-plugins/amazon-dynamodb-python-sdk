from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .time_to_live_specification import TimeToLiveSpecification, TimeToLiveSpecificationDict


class UpdateTimeToLiveOutput(SdkBaseModel):
    time_to_live_specification: Optional[TimeToLiveSpecification] = Field(
        default=UNSET, alias="TimeToLiveSpecification"
    )


class UpdateTimeToLiveOutputDict(TypedDict):
    time_to_live_specification: NotRequired[TimeToLiveSpecificationDict]

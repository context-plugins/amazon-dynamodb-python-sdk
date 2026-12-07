from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OnDemandThroughputOverride(SdkBaseModel):
    max_read_request_units: Optional[int] = Field(default=UNSET, alias="MaxReadRequestUnits")
    """Maximum number of read request units for the specified replica table."""


class OnDemandThroughputOverrideDict(TypedDict):
    max_read_request_units: NotRequired[int]

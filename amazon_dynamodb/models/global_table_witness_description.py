from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.witness_status import WitnessStatusOrStr


class GlobalTableWitnessDescription(SdkBaseModel):
    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The name of the Amazon Web Services Region that serves as a witness for the MRSC global table."""

    witness_status: Optional[WitnessStatusOrStr] = Field(default=UNSET, alias="WitnessStatus")
    """The current status of the witness Region in the MRSC global table."""


class GlobalTableWitnessDescriptionDict(TypedDict):
    region_name: NotRequired[str]
    witness_status: NotRequired[WitnessStatusOrStr]

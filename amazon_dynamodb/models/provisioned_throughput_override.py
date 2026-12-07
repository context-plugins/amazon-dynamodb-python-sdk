from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProvisionedThroughputOverride(SdkBaseModel):
    read_capacity_units: Optional[int] = Field(default=UNSET, alias="ReadCapacityUnits")
    """Replica-specific read capacity units. If not specified, uses the source table's read capacity settings."""


class ProvisionedThroughputOverrideDict(TypedDict):
    read_capacity_units: NotRequired[int]

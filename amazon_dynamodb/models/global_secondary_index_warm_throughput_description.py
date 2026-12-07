from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_global_secondary_index_warm_throughput_description import (
    StatusGlobalSecondaryIndexWarmThroughputDescriptionOrStr,
)


class GlobalSecondaryIndexWarmThroughputDescription(SdkBaseModel):
    read_units_per_second: Optional[int] = Field(default=UNSET, alias="ReadUnitsPerSecond")
    """Represents warm throughput read units per second value for a global secondary index."""

    write_units_per_second: Optional[int] = Field(default=UNSET, alias="WriteUnitsPerSecond")
    """Represents warm throughput write units per second value for a global secondary index."""

    status: Optional[StatusGlobalSecondaryIndexWarmThroughputDescriptionOrStr] = Field(default=UNSET, alias="Status")
    """Represents the warm throughput status being created or updated on a global secondary index. The status can only
    be UPDATING or ACTIVE."""


class GlobalSecondaryIndexWarmThroughputDescriptionDict(TypedDict):
    read_units_per_second: NotRequired[int]
    write_units_per_second: NotRequired[int]
    status: NotRequired[StatusGlobalSecondaryIndexWarmThroughputDescriptionOrStr]

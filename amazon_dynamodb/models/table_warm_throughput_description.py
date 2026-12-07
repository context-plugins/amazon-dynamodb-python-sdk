from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_table_warm_throughput_description import StatusTableWarmThroughputDescriptionOrStr


class TableWarmThroughputDescription(SdkBaseModel):
    read_units_per_second: Optional[int] = Field(default=UNSET, alias="ReadUnitsPerSecond")
    """Represents the base table's warm throughput value in read units per second."""

    write_units_per_second: Optional[int] = Field(default=UNSET, alias="WriteUnitsPerSecond")
    """Represents the base table's warm throughput value in write units per second."""

    status: Optional[StatusTableWarmThroughputDescriptionOrStr] = Field(default=UNSET, alias="Status")
    """Represents warm throughput value of the base table."""


class TableWarmThroughputDescriptionDict(TypedDict):
    read_units_per_second: NotRequired[int]
    write_units_per_second: NotRequired[int]
    status: NotRequired[StatusTableWarmThroughputDescriptionOrStr]

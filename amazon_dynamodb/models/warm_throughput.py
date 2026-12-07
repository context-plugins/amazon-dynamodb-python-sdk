from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WarmThroughput(SdkBaseModel):
    read_units_per_second: Optional[int] = Field(default=UNSET, alias="ReadUnitsPerSecond")
    """Represents the number of read operations your base table can instantaneously support."""

    write_units_per_second: Optional[int] = Field(default=UNSET, alias="WriteUnitsPerSecond")
    """Represents the number of write operations your base table can instantaneously support."""


class WarmThroughputDict(TypedDict):
    read_units_per_second: NotRequired[int]
    write_units_per_second: NotRequired[int]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Capacity(SdkBaseModel):
    read_capacity_units: Optional[float] = Field(default=UNSET, alias="ReadCapacityUnits")
    """The total number of read capacity units consumed on a table or an index."""

    write_capacity_units: Optional[float] = Field(default=UNSET, alias="WriteCapacityUnits")
    """The total number of write capacity units consumed on a table or an index."""

    capacity_units: Optional[float] = Field(default=UNSET, alias="CapacityUnits")
    """The total number of capacity units consumed on a table or an index."""


class CapacityDict(TypedDict):
    read_capacity_units: NotRequired[float]
    write_capacity_units: NotRequired[float]
    capacity_units: NotRequired[float]

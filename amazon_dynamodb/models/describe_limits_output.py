from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLimitsOutput(SdkBaseModel):
    account_max_read_capacity_units: Optional[int] = Field(default=UNSET, alias="AccountMaxReadCapacityUnits")
    """The maximum total read capacity units that your account allows you to provision across all of your tables in this
    Region."""

    account_max_write_capacity_units: Optional[int] = Field(default=UNSET, alias="AccountMaxWriteCapacityUnits")
    """The maximum total write capacity units that your account allows you to provision across all of your tables in
    this Region."""

    table_max_read_capacity_units: Optional[int] = Field(default=UNSET, alias="TableMaxReadCapacityUnits")
    """The maximum read capacity units that your account allows you to provision for a new table that you are creating
    in this Region, including the read capacity units provisioned for its global secondary indexes (GSIs)."""

    table_max_write_capacity_units: Optional[int] = Field(default=UNSET, alias="TableMaxWriteCapacityUnits")
    """The maximum write capacity units that your account allows you to provision for a new table that you are creating
    in this Region, including the write capacity units provisioned for its global secondary indexes (GSIs)."""


class DescribeLimitsOutputDict(TypedDict):
    account_max_read_capacity_units: NotRequired[int]
    account_max_write_capacity_units: NotRequired[int]
    table_max_read_capacity_units: NotRequired[int]
    table_max_write_capacity_units: NotRequired[int]

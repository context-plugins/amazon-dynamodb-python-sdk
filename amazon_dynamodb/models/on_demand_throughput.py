from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OnDemandThroughput(SdkBaseModel):
    max_read_request_units: Optional[int] = Field(default=UNSET, alias="MaxReadRequestUnits")
    """Maximum number of read request units for the specified table. To specify a maximum OnDemandThroughput on your
    table, set the value of MaxReadRequestUnits as greater than or equal to 1. To remove the maximum OnDemandThroughput
    that is currently set on your table, set the value of MaxReadRequestUnits to -1."""

    max_write_request_units: Optional[int] = Field(default=UNSET, alias="MaxWriteRequestUnits")
    """Maximum number of write request units for the specified table. To specify a maximum OnDemandThroughput on your
    table, set the value of MaxWriteRequestUnits as greater than or equal to 1. To remove the maximum OnDemandThroughput
    that is currently set on your table, set the value of MaxWriteRequestUnits to -1."""


class OnDemandThroughputDict(TypedDict):
    max_read_request_units: NotRequired[int]
    max_write_request_units: NotRequired[int]

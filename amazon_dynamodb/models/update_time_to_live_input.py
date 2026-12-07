from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .time_to_live_specification import TimeToLiveSpecification, TimeToLiveSpecificationDict


class UpdateTimeToLiveInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table to be configured. You can also provide the Amazon Resource Name (ARN) of the table in this
    parameter."""

    time_to_live_specification: TimeToLiveSpecification = Field(alias="TimeToLiveSpecification")


class UpdateTimeToLiveInputDict(TypedDict):
    table_name: str
    time_to_live_specification: TimeToLiveSpecificationDict

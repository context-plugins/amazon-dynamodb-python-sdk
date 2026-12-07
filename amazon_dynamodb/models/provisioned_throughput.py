from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProvisionedThroughput(SdkBaseModel):
    read_capacity_units: int = Field(alias="ReadCapacityUnits")
    """The maximum number of strongly consistent reads consumed per second before DynamoDB returns a
    ThrottlingException. For more information, see Specifying Read and Write Requirements in the Amazon DynamoDB
    Developer Guide. If read/write capacity mode is PAY_PER_REQUEST the value is set to 0."""

    write_capacity_units: int = Field(alias="WriteCapacityUnits")
    """The maximum number of writes consumed per second before DynamoDB returns a ThrottlingException. For more
    information, see Specifying Read and Write Requirements in the Amazon DynamoDB Developer Guide. If read/write
    capacity mode is PAY_PER_REQUEST the value is set to 0."""


class ProvisionedThroughputDict(TypedDict):
    read_capacity_units: int
    write_capacity_units: int

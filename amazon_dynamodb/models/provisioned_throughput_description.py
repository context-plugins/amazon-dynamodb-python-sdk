from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProvisionedThroughputDescription(SdkBaseModel):
    last_increase_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastIncreaseDateTime")
    """The date and time of the last provisioned throughput increase for this table."""

    last_decrease_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastDecreaseDateTime")
    """The date and time of the last provisioned throughput decrease for this table."""

    number_of_decreases_today: Optional[int] = Field(default=UNSET, alias="NumberOfDecreasesToday")
    """The number of provisioned throughput decreases for this table during this UTC calendar day. For current maximums
    on provisioned throughput decreases, see Service, Account, and Table Quotas in the Amazon DynamoDB Developer
    Guide."""

    read_capacity_units: Optional[int] = Field(default=UNSET, alias="ReadCapacityUnits")
    """The maximum number of strongly consistent reads consumed per second before DynamoDB returns a
    ThrottlingException. Eventually consistent reads require less effort than strongly consistent reads, so a setting of
    50 ReadCapacityUnits per second provides 100 eventually consistent ReadCapacityUnits per second. For a table or
    global secondary index that uses on-demand capacity mode (PAY_PER_REQUEST), this value is 0, because on-demand mode
    does not use provisioned throughput."""

    write_capacity_units: Optional[int] = Field(default=UNSET, alias="WriteCapacityUnits")
    """The maximum number of writes consumed per second before DynamoDB returns a ThrottlingException. For a table or
    global secondary index that uses on-demand capacity mode (PAY_PER_REQUEST), this value is 0, because on-demand mode
    does not use provisioned throughput."""


class ProvisionedThroughputDescriptionDict(TypedDict):
    last_increase_date_time: NotRequired[RFC3339DateTime]
    last_decrease_date_time: NotRequired[RFC3339DateTime]
    number_of_decreases_today: NotRequired[int]
    read_capacity_units: NotRequired[int]
    write_capacity_units: NotRequired[int]

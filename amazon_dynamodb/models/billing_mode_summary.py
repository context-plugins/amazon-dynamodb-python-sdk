from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.billing_mode import BillingModeOrStr


class BillingModeSummary(SdkBaseModel):
    billing_mode: Optional[BillingModeOrStr] = Field(default=UNSET, alias="BillingMode")
    """Controls how you are charged for read and write throughput and how you manage capacity. This setting can be
    changed later. PROVISIONED - Sets the read/write capacity mode to PROVISIONED. We recommend using PROVISIONED for
    predictable workloads. PAY_PER_REQUEST - Sets the read/write capacity mode to PAY_PER_REQUEST. We recommend using
    PAY_PER_REQUEST for unpredictable workloads."""

    last_update_to_pay_per_request_date_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="LastUpdateToPayPerRequestDateTime"
    )
    """Represents the time when PAY_PER_REQUEST was last set as the read/write capacity mode."""


class BillingModeSummaryDict(TypedDict):
    billing_mode: NotRequired[BillingModeOrStr]
    last_update_to_pay_per_request_date_time: NotRequired[RFC3339DateTime]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PointInTimeRecoverySpecification(SdkBaseModel):
    point_in_time_recovery_enabled: bool = Field(alias="PointInTimeRecoveryEnabled")
    """Indicates whether point in time recovery is enabled (true) or disabled (false) on the table."""

    recovery_period_in_days: Optional[int] = Field(default=UNSET, alias="RecoveryPeriodInDays")
    """The number of preceding days for which continuous backups are taken and maintained. Your table data is only
    recoverable to any point-in-time from within the configured recovery period. This parameter is optional. If no value
    is provided, the value will default to 35."""


class PointInTimeRecoverySpecificationDict(TypedDict):
    point_in_time_recovery_enabled: bool
    recovery_period_in_days: NotRequired[int]

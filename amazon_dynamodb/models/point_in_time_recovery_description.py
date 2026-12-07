from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.point_in_time_recovery_status import PointInTimeRecoveryStatusOrStr


class PointInTimeRecoveryDescription(SdkBaseModel):
    point_in_time_recovery_status: Optional[PointInTimeRecoveryStatusOrStr] = Field(
        default=UNSET, alias="PointInTimeRecoveryStatus"
    )
    """The current state of point in time recovery: ENABLED - Point in time recovery is enabled. DISABLED - Point in
    time recovery is disabled."""

    recovery_period_in_days: Optional[int] = Field(default=UNSET, alias="RecoveryPeriodInDays")
    """The number of preceding days for which continuous backups are taken and maintained. Your table data is only
    recoverable to any point-in-time from within the configured recovery period. This parameter is optional."""

    earliest_restorable_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EarliestRestorableDateTime")
    """Specifies the earliest point in time you can restore your table to. You can restore your table to any point in
    time during the last 35 days."""

    latest_restorable_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestRestorableDateTime")
    """LatestRestorableDateTime is typically 5 minutes before the current time."""


class PointInTimeRecoveryDescriptionDict(TypedDict):
    point_in_time_recovery_status: NotRequired[PointInTimeRecoveryStatusOrStr]
    recovery_period_in_days: NotRequired[int]
    earliest_restorable_date_time: NotRequired[RFC3339DateTime]
    latest_restorable_date_time: NotRequired[RFC3339DateTime]

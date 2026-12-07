from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.continuous_backups_status import ContinuousBackupsStatusOrStr
from .point_in_time_recovery_description import PointInTimeRecoveryDescription, PointInTimeRecoveryDescriptionDict


class ContinuousBackupsDescription(SdkBaseModel):
    continuous_backups_status: ContinuousBackupsStatusOrStr = Field(alias="ContinuousBackupsStatus")
    """ContinuousBackupsStatus can be one of the following states: ENABLED, DISABLED"""

    point_in_time_recovery_description: Optional[PointInTimeRecoveryDescription] = Field(
        default=UNSET, alias="PointInTimeRecoveryDescription"
    )


class ContinuousBackupsDescriptionDict(TypedDict):
    continuous_backups_status: ContinuousBackupsStatusOrStr
    point_in_time_recovery_description: NotRequired[PointInTimeRecoveryDescriptionDict]

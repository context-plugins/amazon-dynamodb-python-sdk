from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RestoreSummary(SdkBaseModel):
    source_backup_arn: Optional[str] = Field(default=UNSET, alias="SourceBackupArn")
    """The Amazon Resource Name (ARN) of the backup from which the table was restored."""

    source_table_arn: Optional[str] = Field(default=UNSET, alias="SourceTableArn")
    """The ARN of the source table of the backup that is being restored."""

    restore_date_time: RFC3339DateTime = Field(alias="RestoreDateTime")
    """Point in time or source backup time."""

    restore_in_progress: bool = Field(alias="RestoreInProgress")
    """Indicates if a restore is in progress or not."""


class RestoreSummaryDict(TypedDict):
    source_backup_arn: NotRequired[str]
    source_table_arn: NotRequired[str]
    restore_date_time: RFC3339DateTime
    restore_in_progress: bool

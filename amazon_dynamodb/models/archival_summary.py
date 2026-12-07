from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ArchivalSummary(SdkBaseModel):
    archival_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ArchivalDateTime")
    """The date and time when table archival was initiated by DynamoDB, in UNIX epoch time format."""

    archival_reason: Optional[str] = Field(default=UNSET, alias="ArchivalReason")
    """The reason DynamoDB archived the table. Currently, the only possible value is:
    INACCESSIBLE_ENCRYPTION_CREDENTIALS - The table was archived due to the table's KMS key being inaccessible for more
    than seven days. An On-Demand backup was created at the archival time."""

    archival_backup_arn: Optional[str] = Field(default=UNSET, alias="ArchivalBackupArn")
    """The Amazon Resource Name (ARN) of the backup the table was archived to, when applicable in the archival reason.
    If you wish to restore this backup to the same table name, you will need to delete the original table."""


class ArchivalSummaryDict(TypedDict):
    archival_date_time: NotRequired[RFC3339DateTime]
    archival_reason: NotRequired[str]
    archival_backup_arn: NotRequired[str]

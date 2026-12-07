from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup_summary import BackupSummary, BackupSummaryDict


class ListBackupsOutput(SdkBaseModel):
    backup_summaries: Optional[list[BackupSummary]] = Field(default=UNSET, alias="BackupSummaries")
    """List of BackupSummary objects."""

    last_evaluated_backup_arn: Optional[str] = Field(default=UNSET, alias="LastEvaluatedBackupArn")
    """The ARN of the backup last evaluated when the current page of results was returned, inclusive of the current page
    of results. This value may be specified as the ExclusiveStartBackupArn of a new ListBackups operation in order to
    fetch the next page of results. If LastEvaluatedBackupArn is empty, then the last page of results has been processed
    and there are no more results to be retrieved. If LastEvaluatedBackupArn is not empty, this may or may not indicate
    that there is more data to be returned. All results are guaranteed to have been returned if and only if no value for
    LastEvaluatedBackupArn"""


class ListBackupsOutputDict(TypedDict):
    backup_summaries: NotRequired[list[BackupSummaryDict]]
    last_evaluated_backup_arn: NotRequired[str]

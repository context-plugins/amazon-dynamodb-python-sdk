from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.backup_type_list_backups_input import BackupTypeListBackupsInputOrStr


class ListBackupsInput(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """Lists the backups from the table specified in TableName. You can also provide the Amazon Resource Name (ARN) of
    the table in this parameter."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """Maximum number of backups to return at once."""

    time_range_lower_bound: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TimeRangeLowerBound")
    """Only backups created after this time are listed. TimeRangeLowerBound is inclusive."""

    time_range_upper_bound: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TimeRangeUpperBound")
    """Only backups created before this time are listed. TimeRangeUpperBound is exclusive."""

    exclusive_start_backup_arn: Optional[str] = Field(default=UNSET, alias="ExclusiveStartBackupArn")
    """LastEvaluatedBackupArn is the Amazon Resource Name (ARN) of the backup last evaluated when the current page of
    results was returned, inclusive of the current page of results. This value may be specified as the
    ExclusiveStartBackupArn of a new ListBackups operation in order to fetch the next page of results."""

    backup_type: Optional[BackupTypeListBackupsInputOrStr] = Field(default=UNSET, alias="BackupType")
    """The backups from the table specified by BackupType are listed. Where BackupType can be: USER - On-demand backup
    created by you. (The default setting if no other backup types are specified.) SYSTEM - On-demand backup
    automatically created by DynamoDB. ALL - All types of on-demand backups (USER and SYSTEM)."""


class ListBackupsInputDict(TypedDict):
    table_name: NotRequired[str]
    limit: NotRequired[int]
    time_range_lower_bound: NotRequired[RFC3339DateTime]
    time_range_upper_bound: NotRequired[RFC3339DateTime]
    exclusive_start_backup_arn: NotRequired[str]
    backup_type: NotRequired[BackupTypeListBackupsInputOrStr]

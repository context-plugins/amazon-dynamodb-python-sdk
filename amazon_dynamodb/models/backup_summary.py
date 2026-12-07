from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.backup_status import BackupStatusOrStr
from .enums.backup_type import BackupTypeOrStr


class BackupSummary(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """Name of the table."""

    table_id: Optional[str] = Field(default=UNSET, alias="TableId")
    """Unique identifier for the table."""

    table_arn: Optional[str] = Field(default=UNSET, alias="TableArn")
    """ARN associated with the table."""

    backup_arn: Optional[str] = Field(default=UNSET, alias="BackupArn")
    """ARN associated with the backup."""

    backup_name: Optional[str] = Field(default=UNSET, alias="BackupName")
    """Name of the specified backup."""

    backup_creation_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="BackupCreationDateTime")
    """Time at which the backup was created."""

    backup_expiry_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="BackupExpiryDateTime")
    """Time at which the automatic on-demand backup created by DynamoDB will expire. This SYSTEM on-demand backup
    expires automatically 35 days after its creation."""

    backup_status: Optional[BackupStatusOrStr] = Field(default=UNSET, alias="BackupStatus")
    """Backup can be in one of the following states: CREATING, ACTIVE, DELETED."""

    backup_type: Optional[BackupTypeOrStr] = Field(default=UNSET, alias="BackupType")
    """BackupType: USER - You create and manage these using the on-demand backup feature. SYSTEM - If you delete a table
    with point-in-time recovery enabled, a SYSTEM backup is automatically created and is retained for 35 days (at no
    additional cost). System backups allow you to restore the deleted table to the state it was in just before the point
    of deletion. AWS_BACKUP - On-demand backup created by you from Backup service."""

    backup_size_bytes: Optional[int] = Field(default=UNSET, alias="BackupSizeBytes")
    """Size of the backup in bytes."""


class BackupSummaryDict(TypedDict):
    table_name: NotRequired[str]
    table_id: NotRequired[str]
    table_arn: NotRequired[str]
    backup_arn: NotRequired[str]
    backup_name: NotRequired[str]
    backup_creation_date_time: NotRequired[RFC3339DateTime]
    backup_expiry_date_time: NotRequired[RFC3339DateTime]
    backup_status: NotRequired[BackupStatusOrStr]
    backup_type: NotRequired[BackupTypeOrStr]
    backup_size_bytes: NotRequired[int]

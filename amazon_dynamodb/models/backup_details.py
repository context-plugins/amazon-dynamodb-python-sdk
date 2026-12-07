from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.backup_status import BackupStatusOrStr
from .enums.backup_type import BackupTypeOrStr


class BackupDetails(SdkBaseModel):
    backup_arn: str = Field(alias="BackupArn")
    """ARN associated with the backup."""

    backup_name: str = Field(alias="BackupName")
    """Name of the requested backup."""

    backup_size_bytes: Optional[int] = Field(default=UNSET, alias="BackupSizeBytes")
    """Size of the backup in bytes. DynamoDB updates this value approximately every six hours. Recent changes might not
    be reflected in this value."""

    backup_status: BackupStatusOrStr = Field(alias="BackupStatus")
    """Backup can be in one of the following states: CREATING, ACTIVE, DELETED."""

    backup_type: BackupTypeOrStr = Field(alias="BackupType")
    """BackupType: USER - You create and manage these using the on-demand backup feature. SYSTEM - If you delete a table
    with point-in-time recovery enabled, a SYSTEM backup is automatically created and is retained for 35 days (at no
    additional cost). System backups allow you to restore the deleted table to the state it was in just before the point
    of deletion. AWS_BACKUP - On-demand backup created by you from Backup service."""

    backup_creation_date_time: RFC3339DateTime = Field(alias="BackupCreationDateTime")
    """Time at which the backup was created. This is the request time of the backup."""

    backup_expiry_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="BackupExpiryDateTime")
    """Time at which the automatic on-demand backup created by DynamoDB will expire. This SYSTEM on-demand backup
    expires automatically 35 days after its creation."""


class BackupDetailsDict(TypedDict):
    backup_arn: str
    backup_name: str
    backup_size_bytes: NotRequired[int]
    backup_status: BackupStatusOrStr
    backup_type: BackupTypeOrStr
    backup_creation_date_time: RFC3339DateTime
    backup_expiry_date_time: NotRequired[RFC3339DateTime]

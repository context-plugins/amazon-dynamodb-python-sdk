from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup_details import BackupDetails, BackupDetailsDict


class CreateBackupOutput(SdkBaseModel):
    backup_details: Optional[BackupDetails] = Field(default=UNSET, alias="BackupDetails")


class CreateBackupOutputDict(TypedDict):
    backup_details: NotRequired[BackupDetailsDict]

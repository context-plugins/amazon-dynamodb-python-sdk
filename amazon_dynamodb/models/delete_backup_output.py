from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup_description import BackupDescription, BackupDescriptionDict


class DeleteBackupOutput(SdkBaseModel):
    backup_description: Optional[BackupDescription] = Field(default=UNSET, alias="BackupDescription")


class DeleteBackupOutputDict(TypedDict):
    backup_description: NotRequired[BackupDescriptionDict]

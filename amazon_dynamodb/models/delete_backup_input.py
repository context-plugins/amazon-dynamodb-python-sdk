from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteBackupInput(SdkBaseModel):
    backup_arn: str = Field(alias="BackupArn")
    """The ARN associated with the backup."""


class DeleteBackupInputDict(TypedDict):
    backup_arn: str

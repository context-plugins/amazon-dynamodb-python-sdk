from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateBackupInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter."""

    backup_name: str = Field(alias="BackupName")
    """Specified name for the backup."""


class CreateBackupInputDict(TypedDict):
    table_name: str
    backup_name: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeBackupInput(SdkBaseModel):
    backup_arn: str = Field(alias="BackupArn")
    """The Amazon Resource Name (ARN) associated with the backup."""


class DescribeBackupInputDict(TypedDict):
    backup_arn: str

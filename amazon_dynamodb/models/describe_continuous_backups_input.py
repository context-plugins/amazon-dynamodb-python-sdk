from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeContinuousBackupsInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """Name of the table for which the customer wants to check the continuous backups and point in time recovery
    settings. You can also provide the Amazon Resource Name (ARN) of the table in this parameter."""


class DescribeContinuousBackupsInputDict(TypedDict):
    table_name: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeGlobalTableSettingsInput(SdkBaseModel):
    global_table_name: str = Field(alias="GlobalTableName")
    """The name of the global table to describe."""


class DescribeGlobalTableSettingsInputDict(TypedDict):
    global_table_name: str

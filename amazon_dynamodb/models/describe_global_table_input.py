from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeGlobalTableInput(SdkBaseModel):
    global_table_name: str = Field(alias="GlobalTableName")
    """The name of the global table."""


class DescribeGlobalTableInputDict(TypedDict):
    global_table_name: str

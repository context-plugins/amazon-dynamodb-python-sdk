from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_table import GlobalTable, GlobalTableDict


class ListGlobalTablesOutput(SdkBaseModel):
    global_tables: Optional[list[GlobalTable]] = Field(default=UNSET, alias="GlobalTables")
    """List of global table names."""

    last_evaluated_global_table_name: Optional[str] = Field(default=UNSET, alias="LastEvaluatedGlobalTableName")
    """Last evaluated global table name."""


class ListGlobalTablesOutputDict(TypedDict):
    global_tables: NotRequired[list[GlobalTableDict]]
    last_evaluated_global_table_name: NotRequired[str]

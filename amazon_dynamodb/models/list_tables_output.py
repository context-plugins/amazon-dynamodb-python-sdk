from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTablesOutput(SdkBaseModel):
    table_names: Optional[list[str]] = Field(default=UNSET, alias="TableNames")
    """The names of the tables associated with the current account at the current endpoint. The maximum size of this
    array is 100. If LastEvaluatedTableName also appears in the output, you can use this value as the
    ExclusiveStartTableName parameter in a subsequent ListTables request and obtain the next page of results."""

    last_evaluated_table_name: Optional[str] = Field(default=UNSET, alias="LastEvaluatedTableName")
    """The name of the last table in the current page of results. Use this value as the ExclusiveStartTableName in a new
    request to obtain the next page of results, until all the table names are returned. If you do not receive a
    LastEvaluatedTableName value in the response, this means that there are no more table names to be retrieved."""


class ListTablesOutputDict(TypedDict):
    table_names: NotRequired[list[str]]
    last_evaluated_table_name: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListGlobalTablesInput(SdkBaseModel):
    exclusive_start_global_table_name: Optional[str] = Field(default=UNSET, alias="ExclusiveStartGlobalTableName")
    """The first global table name that this operation will evaluate."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of table names to return, if the parameter is not specified DynamoDB defaults to 100. If the
    number of global tables DynamoDB finds reaches this limit, it stops the operation and returns the table names
    collected up to that point, with a table name in the LastEvaluatedGlobalTableName to apply in a subsequent operation
    to the ExclusiveStartGlobalTableName parameter."""

    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """Lists the global tables in a specific Region."""


class ListGlobalTablesInputDict(TypedDict):
    exclusive_start_global_table_name: NotRequired[str]
    limit: NotRequired[int]
    region_name: NotRequired[str]

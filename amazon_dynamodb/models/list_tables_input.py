from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTablesInput(SdkBaseModel):
    exclusive_start_table_name: Optional[str] = Field(default=UNSET, alias="ExclusiveStartTableName")
    """The first table name that this operation will evaluate. Use the value that was returned for
    LastEvaluatedTableName in a previous operation, so that you can obtain the next page of results."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """A maximum number of table names to return. If this parameter is not specified, the limit is 100."""


class ListTablesInputDict(TypedDict):
    exclusive_start_table_name: NotRequired[str]
    limit: NotRequired[int]

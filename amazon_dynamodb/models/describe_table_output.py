from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_description import TableDescription, TableDescriptionDict


class DescribeTableOutput(SdkBaseModel):
    table: Optional[TableDescription] = Field(default=UNSET, alias="Table")


class DescribeTableOutputDict(TypedDict):
    table: NotRequired[TableDescriptionDict]

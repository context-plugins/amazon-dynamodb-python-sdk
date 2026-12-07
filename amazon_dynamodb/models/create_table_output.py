from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_description import TableDescription, TableDescriptionDict


class CreateTableOutput(SdkBaseModel):
    table_description: Optional[TableDescription] = Field(default=UNSET, alias="TableDescription")


class CreateTableOutputDict(TypedDict):
    table_description: NotRequired[TableDescriptionDict]

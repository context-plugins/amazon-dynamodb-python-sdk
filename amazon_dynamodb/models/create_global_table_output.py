from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_table_description import GlobalTableDescription, GlobalTableDescriptionDict


class CreateGlobalTableOutput(SdkBaseModel):
    global_table_description: Optional[GlobalTableDescription] = Field(default=UNSET, alias="GlobalTableDescription")


class CreateGlobalTableOutputDict(TypedDict):
    global_table_description: NotRequired[GlobalTableDescriptionDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .import_table_description import ImportTableDescription, ImportTableDescriptionDict


class ImportTableOutput(SdkBaseModel):
    import_table_description: ImportTableDescription = Field(alias="ImportTableDescription")


class ImportTableOutputDict(TypedDict):
    import_table_description: ImportTableDescriptionDict

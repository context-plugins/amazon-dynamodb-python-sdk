from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .import_table_description import ImportTableDescription, ImportTableDescriptionDict


class DescribeImportOutput(SdkBaseModel):
    import_table_description: ImportTableDescription = Field(alias="ImportTableDescription")


class DescribeImportOutputDict(TypedDict):
    import_table_description: ImportTableDescriptionDict

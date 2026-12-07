from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_description import ExportDescription, ExportDescriptionDict


class ExportTableToPointInTimeOutput(SdkBaseModel):
    export_description: Optional[ExportDescription] = Field(default=UNSET, alias="ExportDescription")


class ExportTableToPointInTimeOutputDict(TypedDict):
    export_description: NotRequired[ExportDescriptionDict]

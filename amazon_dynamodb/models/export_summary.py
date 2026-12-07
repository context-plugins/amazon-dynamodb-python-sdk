from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.export_status import ExportStatusOrStr
from .enums.export_type import ExportTypeOrStr


class ExportSummary(SdkBaseModel):
    export_arn: Optional[str] = Field(default=UNSET, alias="ExportArn")
    """The Amazon Resource Name (ARN) of the export."""

    export_status: Optional[ExportStatusOrStr] = Field(default=UNSET, alias="ExportStatus")
    """Export can be in one of the following states: IN_PROGRESS, COMPLETED, or FAILED."""

    export_type: Optional[ExportTypeOrStr] = Field(default=UNSET, alias="ExportType")
    """The type of export that was performed. Valid values are FULL_EXPORT or INCREMENTAL_EXPORT."""


class ExportSummaryDict(TypedDict):
    export_arn: NotRequired[str]
    export_status: NotRequired[ExportStatusOrStr]
    export_type: NotRequired[ExportTypeOrStr]

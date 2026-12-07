from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_summary import ExportSummary, ExportSummaryDict


class ListExportsOutput(SdkBaseModel):
    export_summaries: Optional[list[ExportSummary]] = Field(default=UNSET, alias="ExportSummaries")
    """A list of ExportSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If this value is returned, there are additional results to be displayed. To retrieve them, call ListExports
    again, with NextToken set to this value."""


class ListExportsOutputDict(TypedDict):
    export_summaries: NotRequired[list[ExportSummaryDict]]
    next_token: NotRequired[str]

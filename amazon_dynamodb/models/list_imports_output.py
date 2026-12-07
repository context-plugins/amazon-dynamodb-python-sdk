from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_summary import ImportSummary, ImportSummaryDict


class ListImportsOutput(SdkBaseModel):
    import_summary_list: Optional[list[ImportSummary]] = Field(default=UNSET, alias="ImportSummaryList")
    """A list of ImportSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If this value is returned, there are additional results to be displayed. To retrieve them, call ListImports
    again, with NextToken set to this value."""


class ListImportsOutputDict(TypedDict):
    import_summary_list: NotRequired[list[ImportSummaryDict]]
    next_token: NotRequired[str]

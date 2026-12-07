from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bulk_operation_summary import BulkOperationSummary, BulkOperationSummaryDict


class ListBulkOperationsOutput(SdkBaseModel):
    bulk_operations_summary_list: Optional[list[BulkOperationSummary]] = Field(
        default=UNSET, alias="BulkOperationsSummaryList"
    )
    """A list of bulk operation summaries for the current Amazon Web Services account and Amazon Web Services Region."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If this value is returned, there are additional results to be displayed. To retrieve them, call
    ListBulkOperations again, with NextToken set to this value."""


class ListBulkOperationsOutputDict(TypedDict):
    bulk_operations_summary_list: NotRequired[list[BulkOperationSummaryDict]]
    next_token: NotRequired[str]

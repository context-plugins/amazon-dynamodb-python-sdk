from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.bulk_operation_status_bulk_operation_summary import BulkOperationStatusBulkOperationSummaryOrStr


class BulkOperationSummary(SdkBaseModel):
    bulk_operation_arn: str = Field(alias="BulkOperationArn")
    """The Amazon Resource Name (ARN) of the bulk operation."""

    bulk_operation_status: BulkOperationStatusBulkOperationSummaryOrStr = Field(alias="BulkOperationStatus")
    """The current status of the bulk operation."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The time when DynamoDB accepted the start request."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time when the operation reached a terminal status. DynamoDB omits this value while the operation remains in
    progress."""


class BulkOperationSummaryDict(TypedDict):
    bulk_operation_arn: str
    bulk_operation_status: BulkOperationStatusBulkOperationSummaryOrStr
    start_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]

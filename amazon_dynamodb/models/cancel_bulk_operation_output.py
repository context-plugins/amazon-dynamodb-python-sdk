from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.bulk_operation_status_cancel_bulk_operation_output import BulkOperationStatusCancelBulkOperationOutputOrStr


class CancelBulkOperationOutput(SdkBaseModel):
    bulk_operation_arn: str = Field(alias="BulkOperationArn")
    """The Amazon Resource Name (ARN) of the bulk operation for which DynamoDB accepted the cancellation request."""

    bulk_operation_status: BulkOperationStatusCancelBulkOperationOutputOrStr = Field(alias="BulkOperationStatus")
    """The status returned after DynamoDB accepts the cancellation request. This value is CANCELLING. Use
    DescribeBulkOperation to determine when the operation reaches CANCELLED."""


class CancelBulkOperationOutputDict(TypedDict):
    bulk_operation_arn: str
    bulk_operation_status: BulkOperationStatusCancelBulkOperationOutputOrStr

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelBulkOperationInput(SdkBaseModel):
    bulk_operation_arn: str = Field(alias="BulkOperationArn")
    """The Amazon Resource Name (ARN) of the bulk operation to cancel."""


class CancelBulkOperationInputDict(TypedDict):
    bulk_operation_arn: str

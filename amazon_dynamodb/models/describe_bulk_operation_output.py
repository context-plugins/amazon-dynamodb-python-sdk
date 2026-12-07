from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bulk_operation_description import BulkOperationDescription, BulkOperationDescriptionDict


class DescribeBulkOperationOutput(SdkBaseModel):
    bulk_operation_description: BulkOperationDescription = Field(alias="BulkOperationDescription")


class DescribeBulkOperationOutputDict(TypedDict):
    bulk_operation_description: BulkOperationDescriptionDict

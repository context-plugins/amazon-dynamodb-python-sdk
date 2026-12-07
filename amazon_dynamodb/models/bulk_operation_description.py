from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bulk_operation_table_detail import BulkOperationTableDetail, BulkOperationTableDetailDict
from .bulk_operation_usage import BulkOperationUsage, BulkOperationUsageDict
from .enums.bulk_operation_status import BulkOperationStatusOrStr
from .enums.performance_tier import PerformanceTierOrStr
from .input_s3_configuration import InputS3Configuration, InputS3ConfigurationDict
from .output_s3_configuration import OutputS3Configuration, OutputS3ConfigurationDict


class BulkOperationDescription(SdkBaseModel):
    bulk_operation_arn: Optional[str] = Field(default=UNSET, alias="BulkOperationArn")
    """The Amazon Resource Name (ARN) of the bulk operation."""

    bulk_operation_status: Optional[BulkOperationStatusOrStr] = Field(default=UNSET, alias="BulkOperationStatus")
    """The current status of the bulk operation can be one of the following values: IN_PROGRESS DynamoDB is processing
    the input. COMPLETED The bulk operation finished without parsing or validation errors. Condition-check failures do
    not cause the operation to complete with errors. COMPLETED_WITH_ERRORS The bulk operation finished, but DynamoDB
    couldn't process at least one input item because of a parsing or validation error. When you enable ERROR output,
    DynamoDB writes the details to the configured Amazon S3 output location. CANCELLING DynamoDB accepted a cancellation
    request and is stopping the op"""

    table_details: Optional[list[BulkOperationTableDetail]] = Field(default=UNSET, alias="TableDetails")
    """A list containing identifying information for the table targeted by the bulk operation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token associated with the start request."""

    input_s3_configuration: Optional[InputS3Configuration] = Field(default=UNSET, alias="InputS3Configuration")
    output_s3_configuration: Optional[OutputS3Configuration] = Field(default=UNSET, alias="OutputS3Configuration")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when DynamoDB accepted the start request."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time when the operation reached a terminal status. DynamoDB omits this value while the operation remains in
    progress."""

    processed_item_count: Optional[int] = Field(default=UNSET, alias="ProcessedItemCount")
    """The number of input items that DynamoDB has processed. This count includes successful writes, parsing or
    validation failures, and condition-check failures."""

    processed_input_bytes: Optional[int] = Field(default=UNSET, alias="ProcessedInputBytes")
    """The number of bytes that DynamoDB has read from the Amazon S3 input objects."""

    total_input_bytes: Optional[int] = Field(default=UNSET, alias="TotalInputBytes")
    """The total size, in bytes, of the Amazon S3 input objects. DynamoDB omits this value until the initial input-size
    calculation completes."""

    bulk_operation_usage: Optional[list[BulkOperationUsage]] = Field(default=UNSET, alias="BulkOperationUsage")
    """Usage information for the table and its indexes."""

    failed_item_count: Optional[int] = Field(default=UNSET, alias="FailedItemCount")
    """The number of processed input items that failed because of parsing or validation errors. This count is included
    in ProcessedItemCount. Condition-check failures do not increase this count."""

    failure_code: Optional[str] = Field(default=UNSET, alias="FailureCode")
    """A code that identifies why the bulk operation failed or was cancelled. DynamoDB returns this value only when
    BulkOperationStatus is FAILED or CANCELLED."""

    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """A message that describes why the bulk operation failed or was cancelled. DynamoDB returns this value only when
    BulkOperationStatus is FAILED or CANCELLED."""

    max_write_request_units: Optional[int] = Field(default=UNSET, alias="MaxWriteRequestUnits")
    """The maximum write request unit rate configured for the bulk operation."""

    performance_tier: Optional[PerformanceTierOrStr] = Field(default=UNSET, alias="PerformanceTier")
    """The performance tier selected for the bulk operation. Valid values are STANDARD and ACCELERATED. If the start
    request omitted this value, DynamoDB uses STANDARD."""


class BulkOperationDescriptionDict(TypedDict):
    bulk_operation_arn: NotRequired[str]
    bulk_operation_status: NotRequired[BulkOperationStatusOrStr]
    table_details: NotRequired[list[BulkOperationTableDetailDict]]
    client_token: NotRequired[str]
    input_s3_configuration: NotRequired[InputS3ConfigurationDict]
    output_s3_configuration: NotRequired[OutputS3ConfigurationDict]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    processed_item_count: NotRequired[int]
    processed_input_bytes: NotRequired[int]
    total_input_bytes: NotRequired[int]
    bulk_operation_usage: NotRequired[list[BulkOperationUsageDict]]
    failed_item_count: NotRequired[int]
    failure_code: NotRequired[str]
    failure_message: NotRequired[str]
    max_write_request_units: NotRequired[int]
    performance_tier: NotRequired[PerformanceTierOrStr]

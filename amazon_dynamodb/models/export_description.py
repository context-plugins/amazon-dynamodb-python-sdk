from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.export_format import ExportFormatOrStr
from .enums.export_status import ExportStatusOrStr
from .enums.export_type import ExportTypeOrStr
from .enums.s3_sse_algorithm_amazon_dynamo_db_exports_imports_api import (
    S3SseAlgorithmAmazonDynamoDbExportsImportsApiOrStr,
)
from .filter_specification import FilterSpecification, FilterSpecificationDict
from .incremental_export_specification import IncrementalExportSpecification, IncrementalExportSpecificationDict


class ExportDescription(SdkBaseModel):
    export_arn: Optional[str] = Field(default=UNSET, alias="ExportArn")
    """The Amazon Resource Name (ARN) of the table export."""

    export_status: Optional[ExportStatusOrStr] = Field(default=UNSET, alias="ExportStatus")
    """Export can be in one of the following states: IN_PROGRESS, COMPLETED, or FAILED."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time at which the export task began."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time at which the export task completed."""

    export_manifest: Optional[str] = Field(default=UNSET, alias="ExportManifest")
    """The name of the manifest file for the export task."""

    table_arn: Optional[str] = Field(default=UNSET, alias="TableArn")
    """The Amazon Resource Name (ARN) of the table that was exported."""

    table_id: Optional[str] = Field(default=UNSET, alias="TableId")
    """Unique ID of the table that was exported."""

    export_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExportTime")
    """Point in time from which table data was exported."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token that was provided for the export task. A client token makes calls to
    ExportTableToPointInTimeInput idempotent, meaning that multiple identical calls have the same effect as one single
    call."""

    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """The name of the Amazon S3 bucket containing the export."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="S3BucketOwner")
    """The ID of the Amazon Web Services account that owns the bucket containing the export."""

    s3_prefix: Optional[str] = Field(default=UNSET, alias="S3Prefix")
    """The Amazon S3 bucket prefix used as the file name and path of the exported snapshot."""

    s3_sse_algorithm: Optional[S3SseAlgorithmAmazonDynamoDbExportsImportsApiOrStr] = Field(
        default=UNSET, alias="S3SseAlgorithm"
    )
    """Type of encryption used on the bucket where export data is stored. Valid values for S3SseAlgorithm are: AES256 -
    server-side encryption with Amazon S3 managed keys KMS - server-side encryption with KMS managed keys"""

    s3_sse_kms_key_id: Optional[str] = Field(default=UNSET, alias="S3SseKmsKeyId")
    """The ID of the KMS managed key used to encrypt the S3 bucket where export data is stored (if applicable)."""

    failure_code: Optional[str] = Field(default=UNSET, alias="FailureCode")
    """Status code for the result of the failed export."""

    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """Export failure reason description."""

    export_format: Optional[ExportFormatOrStr] = Field(default=UNSET, alias="ExportFormat")
    """The format of the exported data. Valid values for ExportFormat are DYNAMODB_JSON or ION."""

    billed_size_bytes: Optional[int] = Field(default=UNSET, alias="BilledSizeBytes")
    """The billable size of the table export."""

    item_count: Optional[int] = Field(default=UNSET, alias="ItemCount")
    """The number of items exported."""

    export_type: Optional[ExportTypeOrStr] = Field(default=UNSET, alias="ExportType")
    """The type of export that was performed. Valid values are FULL_EXPORT or INCREMENTAL_EXPORT."""

    incremental_export_specification: Optional[IncrementalExportSpecification] = Field(
        default=UNSET, alias="IncrementalExportSpecification"
    )
    filter_specification: Optional[FilterSpecification] = Field(default=UNSET, alias="FilterSpecification")


class ExportDescriptionDict(TypedDict):
    export_arn: NotRequired[str]
    export_status: NotRequired[ExportStatusOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    export_manifest: NotRequired[str]
    table_arn: NotRequired[str]
    table_id: NotRequired[str]
    export_time: NotRequired[RFC3339DateTime]
    client_token: NotRequired[str]
    s3_bucket: NotRequired[str]
    s3_bucket_owner: NotRequired[str]
    s3_prefix: NotRequired[str]
    s3_sse_algorithm: NotRequired[S3SseAlgorithmAmazonDynamoDbExportsImportsApiOrStr]
    s3_sse_kms_key_id: NotRequired[str]
    failure_code: NotRequired[str]
    failure_message: NotRequired[str]
    export_format: NotRequired[ExportFormatOrStr]
    billed_size_bytes: NotRequired[int]
    item_count: NotRequired[int]
    export_type: NotRequired[ExportTypeOrStr]
    incremental_export_specification: NotRequired[IncrementalExportSpecificationDict]
    filter_specification: NotRequired[FilterSpecificationDict]

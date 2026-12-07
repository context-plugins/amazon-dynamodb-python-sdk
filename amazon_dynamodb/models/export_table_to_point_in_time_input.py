from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.export_format_export_table_to_point_in_time_input import ExportFormatExportTableToPointInTimeInputOrStr
from .enums.export_type_export_table_to_point_in_time_input import ExportTypeExportTableToPointInTimeInputOrStr
from .enums.s3_sse_algorithm_export_table_to_point_in_time_input import S3SseAlgorithmExportTableToPointInTimeInputOrStr
from .filter_specification import FilterSpecification, FilterSpecificationDict
from .incremental_export_specification import IncrementalExportSpecification, IncrementalExportSpecificationDict


class ExportTableToPointInTimeInput(SdkBaseModel):
    table_arn: str = Field(alias="TableArn")
    """The Amazon Resource Name (ARN) associated with the table to export."""

    export_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExportTime")
    """Time in the past from which to export table data, counted in seconds from the start of the Unix epoch. The table
    export will be a snapshot of the table's state at this point in time."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Providing a ClientToken makes the call to ExportTableToPointInTimeInput idempotent, meaning that multiple
    identical calls have the same effect as one single call. A client token is valid for 8 hours after the first request
    that uses it is completed. After 8 hours, any request with the same client token is treated as a new request. Do not
    resubmit the same request with the same client token for more than 8 hours, or the result might not be idempotent.
    If you submit a request with the same client token but a change in other parameters within the 8-hour idempotency
    window, DynamoDB returns an Exp"""

    s3_bucket: str = Field(alias="S3Bucket")
    """The name of the Amazon S3 bucket to export the snapshot to."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="S3BucketOwner")
    """The ID of the Amazon Web Services account that owns the bucket the export will be stored in. S3BucketOwner is a
    required parameter when exporting to a S3 bucket in another account."""

    s3_prefix: Optional[str] = Field(default=UNSET, alias="S3Prefix")
    """The Amazon S3 bucket prefix to use as the file name and path of the exported snapshot."""

    s3_sse_algorithm: Optional[S3SseAlgorithmExportTableToPointInTimeInputOrStr] = Field(
        default=UNSET, alias="S3SseAlgorithm"
    )
    """Type of encryption used on the bucket where export data will be stored. Valid values for S3SseAlgorithm are:
    AES256 - server-side encryption with Amazon S3 managed keys KMS - server-side encryption with KMS managed keys"""

    s3_sse_kms_key_id: Optional[str] = Field(default=UNSET, alias="S3SseKmsKeyId")
    """The ID of the KMS managed key used to encrypt the S3 bucket where export data will be stored (if applicable)."""

    export_format: Optional[ExportFormatExportTableToPointInTimeInputOrStr] = Field(default=UNSET, alias="ExportFormat")
    """The format for the exported data. Valid values for ExportFormat are DYNAMODB_JSON or ION."""

    export_type: Optional[ExportTypeExportTableToPointInTimeInputOrStr] = Field(default=UNSET, alias="ExportType")
    """Choice of whether to execute as a full export or incremental export. Valid values are FULL_EXPORT or
    INCREMENTAL_EXPORT. The default value is FULL_EXPORT. If INCREMENTAL_EXPORT is provided, the
    IncrementalExportSpecification must also be used."""

    incremental_export_specification: Optional[IncrementalExportSpecification] = Field(
        default=UNSET, alias="IncrementalExportSpecification"
    )
    filter_specification: Optional[FilterSpecification] = Field(default=UNSET, alias="FilterSpecification")


class ExportTableToPointInTimeInputDict(TypedDict):
    table_arn: str
    export_time: NotRequired[RFC3339DateTime]
    client_token: NotRequired[str]
    s3_bucket: str
    s3_bucket_owner: NotRequired[str]
    s3_prefix: NotRequired[str]
    s3_sse_algorithm: NotRequired[S3SseAlgorithmExportTableToPointInTimeInputOrStr]
    s3_sse_kms_key_id: NotRequired[str]
    export_format: NotRequired[ExportFormatExportTableToPointInTimeInputOrStr]
    export_type: NotRequired[ExportTypeExportTableToPointInTimeInputOrStr]
    incremental_export_specification: NotRequired[IncrementalExportSpecificationDict]
    filter_specification: NotRequired[FilterSpecificationDict]

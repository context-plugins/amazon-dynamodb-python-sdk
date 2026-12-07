from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.import_status_import_summary import ImportStatusImportSummaryOrStr
from .enums.input_format_import_summary import InputFormatImportSummaryOrStr
from .s3_bucket_source import S3BucketSource, S3BucketSourceDict


class ImportSummary(SdkBaseModel):
    import_arn: Optional[str] = Field(default=UNSET, alias="ImportArn")
    """The Amazon Resource Number (ARN) corresponding to the import request."""

    import_status: Optional[ImportStatusImportSummaryOrStr] = Field(default=UNSET, alias="ImportStatus")
    """The status of the import operation."""

    table_arn: Optional[str] = Field(default=UNSET, alias="TableArn")
    """The Amazon Resource Number (ARN) of the table being imported into."""

    s3_bucket_source: Optional[S3BucketSource] = Field(default=UNSET, alias="S3BucketSource")
    cloud_watch_log_group_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogGroupArn")
    """The Amazon Resource Number (ARN) of the Cloudwatch Log Group associated with this import task."""

    input_format: Optional[InputFormatImportSummaryOrStr] = Field(default=UNSET, alias="InputFormat")
    """The format of the source data. Valid values are CSV, DYNAMODB_JSON or ION."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time at which this import task began."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time at which this import task ended."""


class ImportSummaryDict(TypedDict):
    import_arn: NotRequired[str]
    import_status: NotRequired[ImportStatusImportSummaryOrStr]
    table_arn: NotRequired[str]
    s3_bucket_source: NotRequired[S3BucketSourceDict]
    cloud_watch_log_group_arn: NotRequired[str]
    input_format: NotRequired[InputFormatImportSummaryOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]

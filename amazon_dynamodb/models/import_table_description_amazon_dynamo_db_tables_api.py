from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.import_status import ImportStatusOrStr
from .enums.input_compression_type_amazon_dynamo_db_exports_imports_api import (
    InputCompressionTypeAmazonDynamoDbExportsImportsApiOrStr,
)
from .enums.input_format_amazon_dynamo_db_exports_imports_api import InputFormatAmazonDynamoDbExportsImportsApiOrStr
from .input_format_options import InputFormatOptions, InputFormatOptionsDict
from .s3_bucket_source import S3BucketSource, S3BucketSourceDict
from .table_creation_parameters_amazon_dynamo_db_tables_api import (
    TableCreationParametersAmazonDynamoDbTablesApi,
    TableCreationParametersAmazonDynamoDbTablesApiDict,
)


class ImportTableDescriptionAmazonDynamoDbTablesApi(SdkBaseModel):
    import_arn: Optional[str] = Field(default=UNSET, alias="ImportArn")
    """The Amazon Resource Number (ARN) corresponding to the import request."""

    import_status: Optional[ImportStatusOrStr] = Field(default=UNSET, alias="ImportStatus")
    """The status of the import."""

    table_arn: Optional[str] = Field(default=UNSET, alias="TableArn")
    """The Amazon Resource Number (ARN) of the table being imported into."""

    table_id: Optional[str] = Field(default=UNSET, alias="TableId")
    """The table id corresponding to the table created by import table process."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token that was provided for the import task. Reusing the client token on retry makes a call to
    ImportTable idempotent."""

    s3_bucket_source: Optional[S3BucketSource] = Field(default=UNSET, alias="S3BucketSource")
    error_count: Optional[int] = Field(default=UNSET, alias="ErrorCount")
    """The number of errors occurred on importing the source file into the target table."""

    cloud_watch_log_group_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogGroupArn")
    """The Amazon Resource Number (ARN) of the Cloudwatch Log Group associated with the target table."""

    input_format: Optional[InputFormatAmazonDynamoDbExportsImportsApiOrStr] = Field(default=UNSET, alias="InputFormat")
    """The format of the source data going into the target table."""

    input_format_options: Optional[InputFormatOptions] = Field(default=UNSET, alias="InputFormatOptions")
    input_compression_type: Optional[InputCompressionTypeAmazonDynamoDbExportsImportsApiOrStr] = Field(
        default=UNSET, alias="InputCompressionType"
    )
    """The compression options for the data that has been imported into the target table. The values are NONE, GZIP, or
    ZSTD."""

    table_creation_parameters: Optional[TableCreationParametersAmazonDynamoDbTablesApi] = Field(
        default=UNSET, alias="TableCreationParameters"
    )
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when this import task started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time at which the creation of the table associated with this import task completed."""

    processed_size_bytes: Optional[int] = Field(default=UNSET, alias="ProcessedSizeBytes")
    """The total size of data processed from the source file, in Bytes."""

    processed_item_count: Optional[int] = Field(default=UNSET, alias="ProcessedItemCount")
    """The total number of items processed from the source file."""

    imported_item_count: Optional[int] = Field(default=UNSET, alias="ImportedItemCount")
    """The number of items successfully imported into the new table."""

    failure_code: Optional[str] = Field(default=UNSET, alias="FailureCode")
    """The error code corresponding to the failure that the import job ran into during execution."""

    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """The error message corresponding to the failure that the import job ran into during execution."""


class ImportTableDescriptionAmazonDynamoDbTablesApiDict(TypedDict):
    import_arn: NotRequired[str]
    import_status: NotRequired[ImportStatusOrStr]
    table_arn: NotRequired[str]
    table_id: NotRequired[str]
    client_token: NotRequired[str]
    s3_bucket_source: NotRequired[S3BucketSourceDict]
    error_count: NotRequired[int]
    cloud_watch_log_group_arn: NotRequired[str]
    input_format: NotRequired[InputFormatAmazonDynamoDbExportsImportsApiOrStr]
    input_format_options: NotRequired[InputFormatOptionsDict]
    input_compression_type: NotRequired[InputCompressionTypeAmazonDynamoDbExportsImportsApiOrStr]
    table_creation_parameters: NotRequired[TableCreationParametersAmazonDynamoDbTablesApiDict]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    processed_size_bytes: NotRequired[int]
    processed_item_count: NotRequired[int]
    imported_item_count: NotRequired[int]
    failure_code: NotRequired[str]
    failure_message: NotRequired[str]

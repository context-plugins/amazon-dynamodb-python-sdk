from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.input_compression_type_import_table_input import InputCompressionTypeImportTableInputOrStr
from .enums.input_format_import_table_input import InputFormatImportTableInputOrStr
from .input_format_options import InputFormatOptions, InputFormatOptionsDict
from .s3_bucket_source import S3BucketSource, S3BucketSourceDict
from .table_creation_parameters import TableCreationParameters, TableCreationParametersDict


class ImportTableInput(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Providing a ClientToken makes the call to ImportTableInput idempotent, meaning that multiple identical calls have
    the same effect as one single call. A client token is valid for 8 hours after the first request that uses it is
    completed. After 8 hours, any request with the same client token is treated as a new request. Do not resubmit the
    same request with the same client token for more than 8 hours, or the result might not be idempotent. If you submit
    a request with the same client token but a change in other parameters within the 8-hour idempotency window, DynamoDB
    returns an IdempotentParame"""

    s3_bucket_source: S3BucketSource = Field(alias="S3BucketSource")
    input_format: InputFormatImportTableInputOrStr = Field(alias="InputFormat")
    """The format of the source data. Valid values for ImportFormat are CSV, DYNAMODB_JSON or ION."""

    input_format_options: Optional[InputFormatOptions] = Field(default=UNSET, alias="InputFormatOptions")
    input_compression_type: Optional[InputCompressionTypeImportTableInputOrStr] = Field(
        default=UNSET, alias="InputCompressionType"
    )
    """Type of compression to be used on the input coming from the imported table."""

    table_creation_parameters: TableCreationParameters = Field(alias="TableCreationParameters")


class ImportTableInputDict(TypedDict):
    client_token: NotRequired[str]
    s3_bucket_source: S3BucketSourceDict
    input_format: InputFormatImportTableInputOrStr
    input_format_options: NotRequired[InputFormatOptionsDict]
    input_compression_type: NotRequired[InputCompressionTypeImportTableInputOrStr]
    table_creation_parameters: TableCreationParametersDict

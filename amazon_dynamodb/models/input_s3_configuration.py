from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.input_compression_type import InputCompressionTypeOrStr
from .enums.input_format import InputFormatOrStr


class InputS3Configuration(SdkBaseModel):
    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="S3BucketOwner")
    """The Amazon Web Services account ID of the input bucket owner. If you omit this value, DynamoDB uses the Amazon
    Web Services account ID of the requester. S3BucketOwner is required when the bucket is owned by another Amazon Web
    Services account."""

    s3_bucket: str = Field(alias="S3Bucket")
    """The name of the Amazon S3 bucket that contains the input objects."""

    s3_key_prefix: Optional[str] = Field(default=UNSET, alias="S3KeyPrefix")
    """An optional key prefix that limits the input to matching objects in the Amazon S3 bucket."""

    input_format: InputFormatOrStr = Field(alias="InputFormat")
    """The format of the input objects. DYNAMODB_JSON uses JSON Lines, with one JSON record per line. ION uses a
    sequence of Ion structs."""

    input_compression_type: Optional[InputCompressionTypeOrStr] = Field(default=UNSET, alias="InputCompressionType")
    """The compression type of the input objects. Valid values are GZIP, ZSTD, and NONE. If you don't specify a value,
    DynamoDB uses NONE."""


class InputS3ConfigurationDict(TypedDict):
    s3_bucket_owner: NotRequired[str]
    s3_bucket: str
    s3_key_prefix: NotRequired[str]
    input_format: InputFormatOrStr
    input_compression_type: NotRequired[InputCompressionTypeOrStr]

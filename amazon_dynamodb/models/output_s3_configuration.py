from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.output_type import OutputTypeOrStr
from .enums.s3_sse_algorithm import S3SseAlgorithmOrStr


class OutputS3Configuration(SdkBaseModel):
    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="S3BucketOwner")
    """The Amazon Web Services account ID of the output bucket owner. If you omit this value, DynamoDB uses the Amazon
    Web Services account ID of the requester. S3BucketOwner is required when the bucket is owned by another Amazon Web
    Services account."""

    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """The name of the Amazon S3 bucket where DynamoDB writes output records."""

    s3_key_prefix: Optional[str] = Field(default=UNSET, alias="S3KeyPrefix")
    """An optional key prefix under which DynamoDB writes the output records."""

    s3_sse_algorithm: Optional[S3SseAlgorithmOrStr] = Field(default=UNSET, alias="S3SseAlgorithm")
    """The server-side encryption algorithm for the output objects. Valid values are AES256 and KMS. If you don't
    specify a value, Amazon S3 applies the destination bucket's default encryption settings."""

    s3_sse_kms_key_id: Optional[str] = Field(default=UNSET, alias="S3SseKmsKeyId")
    """The identifier of the KMS key that encrypts the output objects. Specify this value when S3SseAlgorithm is KMS.
    Don't specify it when the algorithm is AES256."""

    output_type: list[OutputTypeOrStr] = Field(alias="OutputType")
    """The following values describe the types of output that DynamoDB writes for individual input items. Include one or
    both values. ERROR Reports input records or input objects that DynamoDB couldn't process. This includes malformed
    input and item validation failures, such as a missing or incorrectly typed primary key attribute or an item that
    exceeds a DynamoDB limit. CONDITION_CHECK_FAILURE Reports the attempted item and, when present, the existing item
    for a write whose condition expression evaluates to false."""


class OutputS3ConfigurationDict(TypedDict):
    s3_bucket_owner: NotRequired[str]
    s3_bucket: NotRequired[str]
    s3_key_prefix: NotRequired[str]
    s3_sse_algorithm: NotRequired[S3SseAlgorithmOrStr]
    s3_sse_kms_key_id: NotRequired[str]
    output_type: list[OutputTypeOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3BucketSource(SdkBaseModel):
    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="S3BucketOwner")
    """The account number of the S3 bucket that is being imported from. If the bucket is owned by the requester this is
    optional."""

    s3_bucket: str = Field(alias="S3Bucket")
    """The S3 bucket that is being imported from."""

    s3_key_prefix: Optional[str] = Field(default=UNSET, alias="S3KeyPrefix")
    """The key prefix shared by all S3 Objects that are being imported."""


class S3BucketSourceDict(TypedDict):
    s3_bucket_owner: NotRequired[str]
    s3_bucket: str
    s3_key_prefix: NotRequired[str]

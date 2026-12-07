from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Stream(SdkBaseModel):
    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamArn")
    """The Amazon Resource Name (ARN) for the stream."""

    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The DynamoDB table with which the stream is associated."""

    stream_label: Optional[str] = Field(default=UNSET, alias="StreamLabel")
    """A timestamp, in ISO 8601 format, for this stream. Note that LatestStreamLabel is not a unique identifier for the
    stream, because it is possible that a stream from another table might have the same timestamp. However, the
    combination of the following three elements is guaranteed to be unique: the Amazon Web Services customer ID. the
    table name the StreamLabel"""


class StreamDict(TypedDict):
    stream_arn: NotRequired[str]
    table_name: NotRequired[str]
    stream_label: NotRequired[str]

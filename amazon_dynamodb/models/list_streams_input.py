from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListStreamsInput(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """If this parameter is provided, then only the streams associated with this table name are returned."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of streams to return. The upper limit is 100."""

    exclusive_start_stream_arn: Optional[str] = Field(default=UNSET, alias="ExclusiveStartStreamArn")
    """The ARN (Amazon Resource Name) of the first item that this operation will evaluate. Use the value that was
    returned for LastEvaluatedStreamArn in the previous operation."""


class ListStreamsInputDict(TypedDict):
    table_name: NotRequired[str]
    limit: NotRequired[int]
    exclusive_start_stream_arn: NotRequired[str]

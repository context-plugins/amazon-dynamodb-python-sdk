from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListExportsInput(SdkBaseModel):
    table_arn: Optional[str] = Field(default=UNSET, alias="TableArn")
    """The Amazon Resource Name (ARN) associated with the exported table."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional string that, if supplied, must be copied from the output of a previous call to ListExports. When
    provided in this manner, the API fetches the next page of results."""


class ListExportsInputDict(TypedDict):
    table_arn: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListImportsInput(SdkBaseModel):
    table_arn: Optional[str] = Field(default=UNSET, alias="TableArn")
    """The Amazon Resource Name (ARN) associated with the table that was imported to."""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The number of ImportSummary objects returned in a single page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional string that, if supplied, must be copied from the output of a previous call to ListImports. When
    provided in this manner, the API fetches the next page of results."""


class ListImportsInputDict(TypedDict):
    table_arn: NotRequired[str]
    page_size: NotRequired[int]
    next_token: NotRequired[str]

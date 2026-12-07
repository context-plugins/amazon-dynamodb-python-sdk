from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListBulkOperationsInput(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of bulk operation summaries to return in one page. If you don't specify a value, DynamoDB uses
    10."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional string that, if supplied, must be copied from the output of a previous call to ListBulkOperations.
    When provided in this manner, the API fetches the next page of results."""


class ListBulkOperationsInputDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsRequest(SdkBaseModel):
    resource_name: str = Field(alias="ResourceName")
    """The name of the DAX resource to which the tags belong."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional token returned from a prior request. Use this token for pagination of results from this action. If
    this parameter is specified, the response includes only results beyond the token."""


class ListTagsRequestDict(TypedDict):
    resource_name: str
    next_token: NotRequired[str]

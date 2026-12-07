from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListContributorInsightsInput(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to for the desired page, if there is one."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return per page."""


class ListContributorInsightsInputDict(TypedDict):
    table_name: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]

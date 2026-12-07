from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contributor_insights_summary import ContributorInsightsSummary, ContributorInsightsSummaryDict


class ListContributorInsightsOutput(SdkBaseModel):
    contributor_insights_summaries: Optional[list[ContributorInsightsSummary]] = Field(
        default=UNSET, alias="ContributorInsightsSummaries"
    )
    """A list of ContributorInsightsSummary."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to go to the next page if there is one."""


class ListContributorInsightsOutputDict(TypedDict):
    contributor_insights_summaries: NotRequired[list[ContributorInsightsSummaryDict]]
    next_token: NotRequired[str]

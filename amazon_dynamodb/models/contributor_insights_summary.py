from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contributor_insights_mode import ContributorInsightsModeOrStr
from .enums.contributor_insights_status import ContributorInsightsStatusOrStr


class ContributorInsightsSummary(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """Name of the table associated with the summary."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """Name of the index associated with the summary, if any."""

    contributor_insights_status: Optional[ContributorInsightsStatusOrStr] = Field(
        default=UNSET, alias="ContributorInsightsStatus"
    )
    """Describes the current status for contributor insights for the given table and index, if applicable."""

    contributor_insights_mode: Optional[ContributorInsightsModeOrStr] = Field(
        default=UNSET, alias="ContributorInsightsMode"
    )
    """Indicates the current mode of CloudWatch Contributor Insights, specifying whether it tracks all access and
    throttled events or throttled events only for the DynamoDB table or index."""


class ContributorInsightsSummaryDict(TypedDict):
    table_name: NotRequired[str]
    index_name: NotRequired[str]
    contributor_insights_status: NotRequired[ContributorInsightsStatusOrStr]
    contributor_insights_mode: NotRequired[ContributorInsightsModeOrStr]

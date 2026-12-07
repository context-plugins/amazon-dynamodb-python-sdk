from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContributorInsightsModeUpdateContributorInsightsOutput(str, Enum):
    """The updated mode of CloudWatch Contributor Insights that determines whether to monitor all access and throttled
    events or to track throttled events exclusively."""

    ACCESSED_AND_THROTTLED_KEYS = "ACCESSED_AND_THROTTLED_KEYS"
    THROTTLED_KEYS = "THROTTLED_KEYS"

    __str__ = str.__str__


ContributorInsightsModeUpdateContributorInsightsOutputOrStr: TypeAlias = Annotated[
    ContributorInsightsModeUpdateContributorInsightsOutput | str,
    open_enum_validator(ContributorInsightsModeUpdateContributorInsightsOutput),
]

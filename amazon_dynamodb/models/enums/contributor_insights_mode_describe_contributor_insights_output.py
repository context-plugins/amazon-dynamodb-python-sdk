from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContributorInsightsModeDescribeContributorInsightsOutput(str, Enum):
    """The mode of CloudWatch Contributor Insights for DynamoDB that determines which events are emitted. Can be set to
    track all access and throttled events or throttled events only."""

    ACCESSED_AND_THROTTLED_KEYS = "ACCESSED_AND_THROTTLED_KEYS"
    THROTTLED_KEYS = "THROTTLED_KEYS"

    __str__ = str.__str__


ContributorInsightsModeDescribeContributorInsightsOutputOrStr: TypeAlias = Annotated[
    ContributorInsightsModeDescribeContributorInsightsOutput | str,
    open_enum_validator(ContributorInsightsModeDescribeContributorInsightsOutput),
]

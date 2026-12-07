from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContributorInsightsModeUpdateContributorInsightsInput(str, Enum):
    """Specifies whether to track all access and throttled events or throttled events only for the DynamoDB table or
    index."""

    ACCESSED_AND_THROTTLED_KEYS = "ACCESSED_AND_THROTTLED_KEYS"
    THROTTLED_KEYS = "THROTTLED_KEYS"

    __str__ = str.__str__


ContributorInsightsModeUpdateContributorInsightsInputOrStr: TypeAlias = Annotated[
    ContributorInsightsModeUpdateContributorInsightsInput | str,
    open_enum_validator(ContributorInsightsModeUpdateContributorInsightsInput),
]

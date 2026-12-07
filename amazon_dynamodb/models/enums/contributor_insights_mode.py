from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContributorInsightsMode(str, Enum):
    """Indicates the current mode of CloudWatch Contributor Insights, specifying whether it tracks all access and
    throttled events or throttled events only for the DynamoDB table or index."""

    ACCESSED_AND_THROTTLED_KEYS = "ACCESSED_AND_THROTTLED_KEYS"
    THROTTLED_KEYS = "THROTTLED_KEYS"

    __str__ = str.__str__


ContributorInsightsModeOrStr: TypeAlias = Annotated[
    ContributorInsightsMode | str, open_enum_validator(ContributorInsightsMode)
]

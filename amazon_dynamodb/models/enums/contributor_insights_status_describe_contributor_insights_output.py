from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContributorInsightsStatusDescribeContributorInsightsOutput(str, Enum):
    """Current status of contributor insights."""

    ENABLING = "ENABLING"
    ENABLED = "ENABLED"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"
    FAILED = "FAILED"

    __str__ = str.__str__


ContributorInsightsStatusDescribeContributorInsightsOutputOrStr: TypeAlias = Annotated[
    ContributorInsightsStatusDescribeContributorInsightsOutput | str,
    open_enum_validator(ContributorInsightsStatusDescribeContributorInsightsOutput),
]

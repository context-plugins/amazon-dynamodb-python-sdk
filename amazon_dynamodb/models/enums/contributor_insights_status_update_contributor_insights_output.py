from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContributorInsightsStatusUpdateContributorInsightsOutput(str, Enum):
    """The status of contributor insights"""

    ENABLING = "ENABLING"
    ENABLED = "ENABLED"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"
    FAILED = "FAILED"

    __str__ = str.__str__


ContributorInsightsStatusUpdateContributorInsightsOutputOrStr: TypeAlias = Annotated[
    ContributorInsightsStatusUpdateContributorInsightsOutput | str,
    open_enum_validator(ContributorInsightsStatusUpdateContributorInsightsOutput),
]

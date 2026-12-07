from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContributorInsightsStatus(str, Enum):
    """Describes the current status for contributor insights for the given table and index, if applicable."""

    ENABLING = "ENABLING"
    ENABLED = "ENABLED"
    DISABLING = "DISABLING"
    DISABLED = "DISABLED"
    FAILED = "FAILED"

    __str__ = str.__str__


ContributorInsightsStatusOrStr: TypeAlias = Annotated[
    ContributorInsightsStatus | str, open_enum_validator(ContributorInsightsStatus)
]

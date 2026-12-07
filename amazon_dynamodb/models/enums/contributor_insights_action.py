from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContributorInsightsAction(str, Enum):
    """Represents the contributor insights action."""

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


ContributorInsightsActionOrStr: TypeAlias = Annotated[
    ContributorInsightsAction | str, open_enum_validator(ContributorInsightsAction)
]

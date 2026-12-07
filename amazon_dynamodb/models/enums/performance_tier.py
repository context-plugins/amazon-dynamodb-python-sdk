from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PerformanceTier(str, Enum):
    """The performance tier selected for the bulk operation. Valid values are STANDARD and ACCELERATED. If the start
    request omitted this value, DynamoDB uses STANDARD."""

    STANDARD = "STANDARD"
    ACCELERATED = "ACCELERATED"

    __str__ = str.__str__


PerformanceTierOrStr: TypeAlias = Annotated[PerformanceTier | str, open_enum_validator(PerformanceTier)]

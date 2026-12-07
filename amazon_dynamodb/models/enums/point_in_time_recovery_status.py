from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PointInTimeRecoveryStatus(str, Enum):
    """The current state of point in time recovery: ENABLED - Point in time recovery is enabled. DISABLED - Point in
    time recovery is disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


PointInTimeRecoveryStatusOrStr: TypeAlias = Annotated[
    PointInTimeRecoveryStatus | str, open_enum_validator(PointInTimeRecoveryStatus)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportStatus(str, Enum):
    """Export can be in one of the following states: IN_PROGRESS, COMPLETED, or FAILED."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


ExportStatusOrStr: TypeAlias = Annotated[ExportStatus | str, open_enum_validator(ExportStatus)]

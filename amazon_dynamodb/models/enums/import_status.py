from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportStatus(str, Enum):
    """The status of the import."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"

    __str__ = str.__str__


ImportStatusOrStr: TypeAlias = Annotated[ImportStatus | str, open_enum_validator(ImportStatus)]

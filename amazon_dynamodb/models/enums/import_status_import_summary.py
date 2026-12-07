from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportStatusImportSummary(str, Enum):
    """The status of the import operation."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"

    __str__ = str.__str__


ImportStatusImportSummaryOrStr: TypeAlias = Annotated[
    ImportStatusImportSummary | str, open_enum_validator(ImportStatusImportSummary)
]

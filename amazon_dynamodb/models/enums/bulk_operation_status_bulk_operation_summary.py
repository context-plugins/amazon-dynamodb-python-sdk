from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BulkOperationStatusBulkOperationSummary(str, Enum):
    """The current status of the bulk operation."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"

    __str__ = str.__str__


BulkOperationStatusBulkOperationSummaryOrStr: TypeAlias = Annotated[
    BulkOperationStatusBulkOperationSummary | str, open_enum_validator(BulkOperationStatusBulkOperationSummary)
]

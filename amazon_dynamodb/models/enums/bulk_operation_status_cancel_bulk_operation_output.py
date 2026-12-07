from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BulkOperationStatusCancelBulkOperationOutput(str, Enum):
    """The status returned after DynamoDB accepts the cancellation request. This value is CANCELLING. Use
    DescribeBulkOperation to determine when the operation reaches CANCELLED."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"

    __str__ = str.__str__


BulkOperationStatusCancelBulkOperationOutputOrStr: TypeAlias = Annotated[
    BulkOperationStatusCancelBulkOperationOutput | str,
    open_enum_validator(BulkOperationStatusCancelBulkOperationOutput),
]

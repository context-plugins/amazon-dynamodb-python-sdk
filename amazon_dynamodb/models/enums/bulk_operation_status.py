from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BulkOperationStatus(str, Enum):
    """The current status of the bulk operation can be one of the following values: IN_PROGRESS DynamoDB is processing
    the input. COMPLETED The bulk operation finished without parsing or validation errors. Condition-check failures do
    not cause the operation to complete with errors. COMPLETED_WITH_ERRORS The bulk operation finished, but DynamoDB
    couldn't process at least one input item because of a parsing or validation error. When you enable ERROR output,
    DynamoDB writes the details to the configured Amazon S3 output location. CANCELLING DynamoDB accepted a cancellation
    request and is stopping the op"""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"

    __str__ = str.__str__


BulkOperationStatusOrStr: TypeAlias = Annotated[BulkOperationStatus | str, open_enum_validator(BulkOperationStatus)]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_statement_request import BatchStatementRequest, BatchStatementRequestDict
from .enums.return_consumed_capacity import ReturnConsumedCapacityOrStr


class BatchExecuteStatementInput(SdkBaseModel):
    statements: list[BatchStatementRequest] = Field(alias="Statements")
    """The list of PartiQL statements representing the batch to run."""

    return_consumed_capacity: Optional[ReturnConsumedCapacityOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )


class BatchExecuteStatementInputDict(TypedDict):
    statements: list[BatchStatementRequestDict]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityOrStr]

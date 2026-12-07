from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_statement_response import BatchStatementResponse, BatchStatementResponseDict
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict


class BatchExecuteStatementOutput(SdkBaseModel):
    responses: Optional[list[BatchStatementResponse]] = Field(default=UNSET, alias="Responses")
    """The response to each PartiQL statement in the batch. The values of the list are ordered according to the ordering
    of the request statements."""

    consumed_capacity: Optional[list[ConsumedCapacity]] = Field(default=UNSET, alias="ConsumedCapacity")
    """The capacity units consumed by the entire operation. The values of the list are ordered according to the ordering
    of the statements."""


class BatchExecuteStatementOutputDict(TypedDict):
    responses: NotRequired[list[BatchStatementResponseDict]]
    consumed_capacity: NotRequired[list[ConsumedCapacityDict]]

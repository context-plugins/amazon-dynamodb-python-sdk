from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict
from .item_response import ItemResponse, ItemResponseDict


class ExecuteTransactionOutput(SdkBaseModel):
    responses: Optional[list[ItemResponse]] = Field(default=UNSET, alias="Responses")
    """The response to a PartiQL transaction."""

    consumed_capacity: Optional[list[ConsumedCapacity]] = Field(default=UNSET, alias="ConsumedCapacity")
    """The capacity units consumed by the entire operation. The values of the list are ordered according to the ordering
    of the statements."""


class ExecuteTransactionOutputDict(TypedDict):
    responses: NotRequired[list[ItemResponseDict]]
    consumed_capacity: NotRequired[list[ConsumedCapacityDict]]

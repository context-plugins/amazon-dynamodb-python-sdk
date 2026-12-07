from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict
from .item_response import ItemResponse, ItemResponseDict


class TransactGetItemsOutput(SdkBaseModel):
    consumed_capacity: Optional[list[ConsumedCapacity]] = Field(default=UNSET, alias="ConsumedCapacity")
    """If the ReturnConsumedCapacity value was TOTAL, this is an array of ConsumedCapacity objects, one for each table
    addressed by TransactGetItem objects in the TransactItems parameter. These ConsumedCapacity objects report the
    read-capacity units consumed by the TransactGetItems call in that table."""

    responses: Optional[list[ItemResponse]] = Field(default=UNSET, alias="Responses")
    """An ordered array of up to 100 ItemResponse objects, each of which corresponds to the TransactGetItem object in
    the same position in the TransactItems array. Each ItemResponse object contains a Map of the name-value pairs that
    are the projected attributes of the requested item. If a requested item could not be retrieved, the corresponding
    ItemResponse object is Null, or if the requested item has no projected attributes, the corresponding ItemResponse
    object is an empty Map."""


class TransactGetItemsOutputDict(TypedDict):
    consumed_capacity: NotRequired[list[ConsumedCapacityDict]]
    responses: NotRequired[list[ItemResponseDict]]

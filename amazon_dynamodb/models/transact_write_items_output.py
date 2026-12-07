from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict


class TransactWriteItemsOutput(SdkBaseModel):
    consumed_capacity: Optional[list[ConsumedCapacity]] = Field(default=UNSET, alias="ConsumedCapacity")
    """The capacity units consumed by the entire TransactWriteItems operation. The values of the list are ordered
    according to the ordering of the TransactItems request parameter. If the table has vector indexes, each element also
    includes a VectorIndexes field with VectorWriteRequestBytes consumed for each affected vector index."""

    item_collection_metrics: Optional[dict[str, Any]] = Field(default=UNSET, alias="ItemCollectionMetrics")
    """A list of tables that were processed by TransactWriteItems and, for each table, information about any item
    collections that were affected by individual UpdateItem, PutItem, or DeleteItem operations."""


class TransactWriteItemsOutputDict(TypedDict):
    consumed_capacity: NotRequired[list[ConsumedCapacityDict]]
    item_collection_metrics: NotRequired[dict[str, Any]]

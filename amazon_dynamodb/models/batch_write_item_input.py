from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.return_consumed_capacity import ReturnConsumedCapacityOrStr
from .enums.return_item_collection_metrics import ReturnItemCollectionMetricsOrStr


class BatchWriteItemInput(SdkBaseModel):
    request_items: dict[str, Any] = Field(alias="RequestItems")
    """A map of one or more table names or table ARNs and, for each table, a list of operations to be performed
    (DeleteRequest or PutRequest). Each element in the map consists of the following: DeleteRequest - Perform a
    DeleteItem operation on the specified item. The item to be deleted is identified by a Key subelement: Key - A map of
    primary key attribute values that uniquely identify the item. Each entry in this map consists of an attribute name
    and an attribute value. For each primary key, you must provide all of the key attributes. For example, with a simple
    primary key, you only need to provide"""

    return_consumed_capacity: Optional[ReturnConsumedCapacityOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    return_item_collection_metrics: Optional[ReturnItemCollectionMetricsOrStr] = Field(
        default=UNSET, alias="ReturnItemCollectionMetrics"
    )
    """Determines whether item collection metrics are returned. If set to SIZE, the response includes statistics about
    item collections, if any, that were modified during the operation are returned in the response. If set to NONE (the
    default), no statistics are returned."""


class BatchWriteItemInputDict(TypedDict):
    request_items: dict[str, Any]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityOrStr]
    return_item_collection_metrics: NotRequired[ReturnItemCollectionMetricsOrStr]

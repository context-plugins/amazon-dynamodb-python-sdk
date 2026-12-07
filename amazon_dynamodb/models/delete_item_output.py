from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict
from .item_collection_metrics import ItemCollectionMetrics, ItemCollectionMetricsDict


class DeleteItemOutput(SdkBaseModel):
    attributes: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Attributes")
    """A map of attribute names to AttributeValue objects, representing the item as it appeared before the DeleteItem
    operation. This map appears in the response only if ReturnValues was specified as ALL_OLD in the request."""

    consumed_capacity: Optional[ConsumedCapacity] = Field(default=UNSET, alias="ConsumedCapacity")
    item_collection_metrics: Optional[ItemCollectionMetrics] = Field(default=UNSET, alias="ItemCollectionMetrics")


class DeleteItemOutputDict(TypedDict):
    attributes: NotRequired[dict[str, AttributeValueDict]]
    consumed_capacity: NotRequired[ConsumedCapacityDict]
    item_collection_metrics: NotRequired[ItemCollectionMetricsDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict
from .item_collection_metrics import ItemCollectionMetrics, ItemCollectionMetricsDict


class UpdateItemOutput(SdkBaseModel):
    attributes: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Attributes")
    """A map of attribute values as they appear before or after the UpdateItem operation, as determined by the
    ReturnValues parameter. The Attributes map is only present if the update was successful and ReturnValues was
    specified as something other than NONE in the request. Each element represents one attribute."""

    consumed_capacity: Optional[ConsumedCapacity] = Field(default=UNSET, alias="ConsumedCapacity")
    item_collection_metrics: Optional[ItemCollectionMetrics] = Field(default=UNSET, alias="ItemCollectionMetrics")


class UpdateItemOutputDict(TypedDict):
    attributes: NotRequired[dict[str, AttributeValueDict]]
    consumed_capacity: NotRequired[ConsumedCapacityDict]
    item_collection_metrics: NotRequired[ItemCollectionMetricsDict]

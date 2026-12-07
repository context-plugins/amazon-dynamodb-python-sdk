from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict
from .item_collection_metrics import ItemCollectionMetrics, ItemCollectionMetricsDict


class PutItemOutput(SdkBaseModel):
    attributes: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Attributes")
    """The attribute values as they appeared before the PutItem operation, but only if ReturnValues is specified as
    ALL_OLD in the request. Each element consists of an attribute name and an attribute value."""

    consumed_capacity: Optional[ConsumedCapacity] = Field(default=UNSET, alias="ConsumedCapacity")
    item_collection_metrics: Optional[ItemCollectionMetrics] = Field(default=UNSET, alias="ItemCollectionMetrics")


class PutItemOutputDict(TypedDict):
    attributes: NotRequired[dict[str, AttributeValueDict]]
    consumed_capacity: NotRequired[ConsumedCapacityDict]
    item_collection_metrics: NotRequired[ItemCollectionMetricsDict]

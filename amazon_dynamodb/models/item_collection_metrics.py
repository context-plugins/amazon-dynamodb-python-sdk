from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class ItemCollectionMetrics(SdkBaseModel):
    item_collection_key: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="ItemCollectionKey")
    """The partition key value of the item collection. This value is the same as the partition key value of the item."""

    size_estimate_range_gb: Optional[list[float]] = Field(default=UNSET, alias="SizeEstimateRangeGB")
    """An estimate of item collection size, in gigabytes. This value is a two-element array containing a lower bound and
    an upper bound for the estimate. The estimate includes the size of all the items in the table, plus the size of all
    attributes projected into all of the local secondary indexes on that table. Use this estimate to measure whether a
    local secondary index is approaching its size limit. The estimate is subject to change over time; therefore, do not
    rely on the precision or accuracy of the estimate."""


class ItemCollectionMetricsDict(TypedDict):
    item_collection_key: NotRequired[dict[str, AttributeValueDict]]
    size_estimate_range_gb: NotRequired[list[float]]

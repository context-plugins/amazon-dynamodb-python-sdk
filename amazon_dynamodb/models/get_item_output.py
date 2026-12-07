from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict


class GetItemOutput(SdkBaseModel):
    item: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Item")
    """A map of attribute names to AttributeValue objects, as specified by ProjectionExpression."""

    consumed_capacity: Optional[ConsumedCapacity] = Field(default=UNSET, alias="ConsumedCapacity")


class GetItemOutputDict(TypedDict):
    item: NotRequired[dict[str, AttributeValueDict]]
    consumed_capacity: NotRequired[ConsumedCapacityDict]

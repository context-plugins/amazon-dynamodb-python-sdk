from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.return_consumed_capacity_transact_get_items_input import ReturnConsumedCapacityTransactGetItemsInputOrStr
from .transact_get_item import TransactGetItem, TransactGetItemDict


class TransactGetItemsInput(SdkBaseModel):
    transact_items: list[TransactGetItem] = Field(alias="TransactItems")
    """An ordered array of up to 100 TransactGetItem objects, each of which contains a Get structure."""

    return_consumed_capacity: Optional[ReturnConsumedCapacityTransactGetItemsInputOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    """A value of TOTAL causes consumed capacity information to be returned, and a value of NONE prevents that
    information from being returned. No other value is valid."""


class TransactGetItemsInputDict(TypedDict):
    transact_items: list[TransactGetItemDict]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityTransactGetItemsInputOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class SearchResultItem(SdkBaseModel):
    item: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Item")
    """A map of attribute names to AttributeValue objects, representing the projected attributes of the item returned by
    the vector search."""

    score: Optional[float] = Field(default=UNSET, alias="Score")
    """The similarity score for this item relative to the search vector. The interpretation depends on the distance
    function configured for the vector index."""


class SearchResultItemDict(TypedDict):
    item: NotRequired[dict[str, AttributeValueDict]]
    score: NotRequired[float]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_result_item import SearchResultItem, SearchResultItemDict
from .vector_capacity import VectorCapacity, VectorCapacityDict


class SearchVectorsOutput(SdkBaseModel):
    consumed_capacity: Optional[VectorCapacity] = Field(default=UNSET, alias="ConsumedCapacity")
    search_results: Optional[list[SearchResultItem]] = Field(default=UNSET, alias="SearchResults")
    """A list of items returned by the vector similarity search, sorted by similarity with the most similar item first.
    Each item contains the projected attributes and a similarity score."""


class SearchVectorsOutputDict(TypedDict):
    consumed_capacity: NotRequired[VectorCapacityDict]
    search_results: NotRequired[list[SearchResultItemDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VectorCapacity(SdkBaseModel):
    vector_search_request_bytes: Optional[float] = Field(default=UNSET, alias="VectorSearchRequestBytes")
    """The number of vector search request bytes consumed by a SearchVectors operation."""

    vector_write_request_bytes: Optional[float] = Field(default=UNSET, alias="VectorWriteRequestBytes")
    """The number of vector write request bytes consumed when writing to a vector index. Reported for write operations
    that modify attributes indexed by a vector index."""


class VectorCapacityDict(TypedDict):
    vector_search_request_bytes: NotRequired[float]
    vector_write_request_bytes: NotRequired[float]

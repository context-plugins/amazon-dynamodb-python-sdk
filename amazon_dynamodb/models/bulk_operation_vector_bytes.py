from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BulkOperationVectorBytes(SdkBaseModel):
    bulk_put_vector_bytes: Optional[int] = Field(default=UNSET, alias="BulkPutVectorBytes")
    """The number of bulk put vector bytes used on the vector index."""


class BulkOperationVectorBytesDict(TypedDict):
    bulk_put_vector_bytes: NotRequired[int]

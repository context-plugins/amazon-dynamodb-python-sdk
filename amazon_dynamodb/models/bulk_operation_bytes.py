from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BulkOperationBytes(SdkBaseModel):
    bulk_put_bytes: Optional[int] = Field(default=UNSET, alias="BulkPutBytes")
    """The number of bulk put bytes."""


class BulkOperationBytesDict(TypedDict):
    bulk_put_bytes: NotRequired[int]

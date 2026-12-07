from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVectorIndexAction(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the vector index to delete."""


class DeleteVectorIndexActionDict(TypedDict):
    index_name: str

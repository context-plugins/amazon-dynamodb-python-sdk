from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteGlobalSecondaryIndexAction(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the global secondary index to be deleted."""


class DeleteGlobalSecondaryIndexActionDict(TypedDict):
    index_name: str

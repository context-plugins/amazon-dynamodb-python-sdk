from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteReplicaAction(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The Region of the replica to be removed."""


class DeleteReplicaActionDict(TypedDict):
    region_name: str

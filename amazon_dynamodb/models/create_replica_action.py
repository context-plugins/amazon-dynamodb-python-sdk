from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateReplicaAction(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The Region of the replica to be added."""


class CreateReplicaActionDict(TypedDict):
    region_name: str

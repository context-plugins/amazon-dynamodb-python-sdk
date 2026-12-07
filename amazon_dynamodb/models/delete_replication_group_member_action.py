from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteReplicationGroupMemberAction(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The Region where the replica exists."""


class DeleteReplicationGroupMemberActionDict(TypedDict):
    region_name: str

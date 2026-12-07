from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteGlobalTableWitnessGroupMemberAction(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The witness Region name to be removed from the MRSC global table."""


class DeleteGlobalTableWitnessGroupMemberActionDict(TypedDict):
    region_name: str

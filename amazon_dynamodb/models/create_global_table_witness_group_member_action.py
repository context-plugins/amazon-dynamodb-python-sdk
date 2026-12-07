from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateGlobalTableWitnessGroupMemberAction(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The Amazon Web Services Region name to be added as a witness Region for the MRSC global table. The witness must
    be in a different Region than the replicas and within the same Region set: US Region set: US East (N. Virginia), US
    East (Ohio), US West (Oregon) EU Region set: Europe (Ireland), Europe (London), Europe (Paris), Europe (Frankfurt)
    AP Region set: Asia Pacific (Tokyo), Asia Pacific (Seoul), Asia Pacific (Osaka)"""


class CreateGlobalTableWitnessGroupMemberActionDict(TypedDict):
    region_name: str

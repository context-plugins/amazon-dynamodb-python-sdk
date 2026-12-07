from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet_group import SubnetGroup, SubnetGroupDict


class CreateSubnetGroupResponse(SdkBaseModel):
    subnet_group: Optional[SubnetGroup] = Field(default=UNSET, alias="SubnetGroup")


class CreateSubnetGroupResponseDict(TypedDict):
    subnet_group: NotRequired[SubnetGroupDict]

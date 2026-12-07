from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.supported_network_type import SupportedNetworkTypeOrStr
from .subnet import Subnet, SubnetDict


class SubnetGroup(SdkBaseModel):
    subnet_group_name: Optional[str] = Field(default=UNSET, alias="SubnetGroupName")
    """The name of the subnet group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the subnet group."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The Amazon Virtual Private Cloud identifier (VPC ID) of the subnet group."""

    subnets: Optional[list[Subnet]] = Field(default=UNSET, alias="Subnets")
    """A list of subnets associated with the subnet group."""

    supported_network_types: Optional[list[SupportedNetworkTypeOrStr]] = Field(
        default=UNSET, alias="SupportedNetworkTypes"
    )
    """The network types supported by this subnet. Returns an array of strings that can include ipv4, ipv6, or both,
    indicating whether the subnet group supports IPv4 only, IPv6 only, or dual-stack deployments."""


class SubnetGroupDict(TypedDict):
    subnet_group_name: NotRequired[str]
    description: NotRequired[str]
    vpc_id: NotRequired[str]
    subnets: NotRequired[list[SubnetDict]]
    supported_network_types: NotRequired[list[SupportedNetworkTypeOrStr]]

from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateReplicationGroupMemberAction(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The Region of the replica to disassociate. Set this value to the Region where you send the UpdateTable request.
    You must use credentials for the account that owns the replica."""

    disassociation_mode: Literal["WAIT_FOR_REPLICATION"] = Field(
        default="WAIT_FOR_REPLICATION", alias="DisassociationMode"
    )
    """The mode for handling pending replication before disassociation completes. You must specify WAIT_FOR_REPLICATION.
    For more information, see Disassociating a global table replica in the Amazon DynamoDB Developer Guide."""


class DisassociateReplicationGroupMemberActionDict(TypedDict):
    region_name: str
    disassociation_mode: Literal["WAIT_FOR_REPLICATION"]

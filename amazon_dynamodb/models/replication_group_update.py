from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_replication_group_member_action import (
    CreateReplicationGroupMemberAction,
    CreateReplicationGroupMemberActionDict,
)
from .delete_replication_group_member_action import (
    DeleteReplicationGroupMemberAction,
    DeleteReplicationGroupMemberActionDict,
)
from .disassociate_replication_group_member_action import (
    DisassociateReplicationGroupMemberAction,
    DisassociateReplicationGroupMemberActionDict,
)
from .update_replication_group_member_action import (
    UpdateReplicationGroupMemberAction,
    UpdateReplicationGroupMemberActionDict,
)


class ReplicationGroupUpdate(SdkBaseModel):
    create: Optional[CreateReplicationGroupMemberAction] = Field(default=UNSET, alias="Create")
    update: Optional[UpdateReplicationGroupMemberAction] = Field(default=UNSET, alias="Update")
    delete: Optional[DeleteReplicationGroupMemberAction] = Field(default=UNSET, alias="Delete")
    disassociate: Optional[DisassociateReplicationGroupMemberAction] = Field(default=UNSET, alias="Disassociate")


class ReplicationGroupUpdateDict(TypedDict):
    create: NotRequired[CreateReplicationGroupMemberActionDict]
    update: NotRequired[UpdateReplicationGroupMemberActionDict]
    delete: NotRequired[DeleteReplicationGroupMemberActionDict]
    disassociate: NotRequired[DisassociateReplicationGroupMemberActionDict]

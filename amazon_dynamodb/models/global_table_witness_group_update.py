from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_global_table_witness_group_member_action import (
    CreateGlobalTableWitnessGroupMemberAction,
    CreateGlobalTableWitnessGroupMemberActionDict,
)
from .delete_global_table_witness_group_member_action import (
    DeleteGlobalTableWitnessGroupMemberAction,
    DeleteGlobalTableWitnessGroupMemberActionDict,
)


class GlobalTableWitnessGroupUpdate(SdkBaseModel):
    create: Optional[CreateGlobalTableWitnessGroupMemberAction] = Field(default=UNSET, alias="Create")
    delete: Optional[DeleteGlobalTableWitnessGroupMemberAction] = Field(default=UNSET, alias="Delete")


class GlobalTableWitnessGroupUpdateDict(TypedDict):
    create: NotRequired[CreateGlobalTableWitnessGroupMemberActionDict]
    delete: NotRequired[DeleteGlobalTableWitnessGroupMemberActionDict]

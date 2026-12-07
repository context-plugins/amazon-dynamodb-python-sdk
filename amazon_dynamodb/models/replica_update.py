from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_replica_action import CreateReplicaAction, CreateReplicaActionDict
from .delete_replica_action import DeleteReplicaAction, DeleteReplicaActionDict


class ReplicaUpdate(SdkBaseModel):
    create: Optional[CreateReplicaAction] = Field(default=UNSET, alias="Create")
    delete: Optional[DeleteReplicaAction] = Field(default=UNSET, alias="Delete")


class ReplicaUpdateDict(TypedDict):
    create: NotRequired[CreateReplicaActionDict]
    delete: NotRequired[DeleteReplicaActionDict]

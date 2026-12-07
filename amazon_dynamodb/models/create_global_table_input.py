from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .replica import Replica, ReplicaDict


class CreateGlobalTableInput(SdkBaseModel):
    global_table_name: str = Field(alias="GlobalTableName")
    """The global table name."""

    replication_group: list[Replica] = Field(alias="ReplicationGroup")
    """The Regions where the global table needs to be created."""


class CreateGlobalTableInputDict(TypedDict):
    global_table_name: str
    replication_group: list[ReplicaDict]

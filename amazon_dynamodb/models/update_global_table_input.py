from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .replica_update import ReplicaUpdate, ReplicaUpdateDict


class UpdateGlobalTableInput(SdkBaseModel):
    global_table_name: str = Field(alias="GlobalTableName")
    """The global table name."""

    replica_updates: list[ReplicaUpdate] = Field(alias="ReplicaUpdates")
    """A list of Regions that should be added or removed from the global table."""


class UpdateGlobalTableInputDict(TypedDict):
    global_table_name: str
    replica_updates: list[ReplicaUpdateDict]

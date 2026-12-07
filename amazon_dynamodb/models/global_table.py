from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replica import Replica, ReplicaDict


class GlobalTable(SdkBaseModel):
    global_table_name: Optional[str] = Field(default=UNSET, alias="GlobalTableName")
    """The global table name."""

    replication_group: Optional[list[Replica]] = Field(default=UNSET, alias="ReplicationGroup")
    """The Regions where the global table has replicas."""


class GlobalTableDict(TypedDict):
    global_table_name: NotRequired[str]
    replication_group: NotRequired[list[ReplicaDict]]

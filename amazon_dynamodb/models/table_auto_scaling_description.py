from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.table_status_table_auto_scaling_description import TableStatusTableAutoScalingDescriptionOrStr
from .replica_auto_scaling_description import ReplicaAutoScalingDescription, ReplicaAutoScalingDescriptionDict


class TableAutoScalingDescription(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table."""

    table_status: Optional[TableStatusTableAutoScalingDescriptionOrStr] = Field(default=UNSET, alias="TableStatus")
    """The current state of the table: CREATING - The table is being created. UPDATING - The table is being updated.
    DELETING - The table is being deleted. ACTIVE - The table is ready for use."""

    replicas: Optional[list[ReplicaAutoScalingDescription]] = Field(default=UNSET, alias="Replicas")
    """Represents replicas of the global table."""


class TableAutoScalingDescriptionDict(TypedDict):
    table_name: NotRequired[str]
    table_status: NotRequired[TableStatusTableAutoScalingDescriptionOrStr]
    replicas: NotRequired[list[ReplicaAutoScalingDescriptionDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.global_table_status import GlobalTableStatusOrStr
from .replica_description import ReplicaDescription, ReplicaDescriptionDict


class GlobalTableDescription(SdkBaseModel):
    replication_group: Optional[list[ReplicaDescription]] = Field(default=UNSET, alias="ReplicationGroup")
    """The Regions where the global table has replicas."""

    global_table_arn: Optional[str] = Field(default=UNSET, alias="GlobalTableArn")
    """The unique identifier of the global table."""

    creation_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDateTime")
    """The creation time of the global table."""

    global_table_status: Optional[GlobalTableStatusOrStr] = Field(default=UNSET, alias="GlobalTableStatus")
    """The current state of the global table: CREATING - The global table is being created. UPDATING - The global table
    is being updated. DELETING - The global table is being deleted. ACTIVE - The global table is ready for use."""

    global_table_name: Optional[str] = Field(default=UNSET, alias="GlobalTableName")
    """The global table name."""


class GlobalTableDescriptionDict(TypedDict):
    replication_group: NotRequired[list[ReplicaDescriptionDict]]
    global_table_arn: NotRequired[str]
    creation_date_time: NotRequired[RFC3339DateTime]
    global_table_status: NotRequired[GlobalTableStatusOrStr]
    global_table_name: NotRequired[str]

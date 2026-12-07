from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_update import AutoScalingSettingsUpdate, AutoScalingSettingsUpdateDict
from .global_secondary_index_auto_scaling_update import (
    GlobalSecondaryIndexAutoScalingUpdate,
    GlobalSecondaryIndexAutoScalingUpdateDict,
)
from .replica_auto_scaling_update import ReplicaAutoScalingUpdate, ReplicaAutoScalingUpdateDict


class UpdateTableReplicaAutoScalingInput(SdkBaseModel):
    global_secondary_index_updates: Optional[list[GlobalSecondaryIndexAutoScalingUpdate]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexUpdates"
    )
    """Represents the auto scaling settings of the global secondary indexes of the replica to be updated."""

    table_name: str = Field(alias="TableName")
    """The name of the global table to be updated. You can also provide the Amazon Resource Name (ARN) of the table in
    this parameter."""

    provisioned_write_capacity_auto_scaling_update: Optional[AutoScalingSettingsUpdate] = Field(
        default=UNSET, alias="ProvisionedWriteCapacityAutoScalingUpdate"
    )
    replica_updates: Optional[list[ReplicaAutoScalingUpdate]] = Field(default=UNSET, alias="ReplicaUpdates")
    """Represents the auto scaling settings of replicas of the table that will be modified."""


class UpdateTableReplicaAutoScalingInputDict(TypedDict):
    global_secondary_index_updates: NotRequired[list[GlobalSecondaryIndexAutoScalingUpdateDict]]
    table_name: str
    provisioned_write_capacity_auto_scaling_update: NotRequired[AutoScalingSettingsUpdateDict]
    replica_updates: NotRequired[list[ReplicaAutoScalingUpdateDict]]

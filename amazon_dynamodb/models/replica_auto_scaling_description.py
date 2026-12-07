from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_description import AutoScalingSettingsDescription, AutoScalingSettingsDescriptionDict
from .enums.replica_status_replica_auto_scaling_description import ReplicaStatusReplicaAutoScalingDescriptionOrStr
from .replica_global_secondary_index_auto_scaling_description import (
    ReplicaGlobalSecondaryIndexAutoScalingDescription,
    ReplicaGlobalSecondaryIndexAutoScalingDescriptionDict,
)


class ReplicaAutoScalingDescription(SdkBaseModel):
    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The Region where the replica exists."""

    global_secondary_indexes: Optional[list[ReplicaGlobalSecondaryIndexAutoScalingDescription]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexes"
    )
    """Replica-specific global secondary index auto scaling settings."""

    replica_provisioned_read_capacity_auto_scaling_settings: Optional[AutoScalingSettingsDescription] = Field(
        default=UNSET, alias="ReplicaProvisionedReadCapacityAutoScalingSettings"
    )
    replica_provisioned_write_capacity_auto_scaling_settings: Optional[AutoScalingSettingsDescription] = Field(
        default=UNSET, alias="ReplicaProvisionedWriteCapacityAutoScalingSettings"
    )
    replica_status: Optional[ReplicaStatusReplicaAutoScalingDescriptionOrStr] = Field(
        default=UNSET, alias="ReplicaStatus"
    )
    """The current state of the replica: CREATING - The replica is being created. UPDATING - The replica is being
    updated. DELETING - The replica is being deleted. ACTIVE - The replica is ready for use."""


class ReplicaAutoScalingDescriptionDict(TypedDict):
    region_name: NotRequired[str]
    global_secondary_indexes: NotRequired[list[ReplicaGlobalSecondaryIndexAutoScalingDescriptionDict]]
    replica_provisioned_read_capacity_auto_scaling_settings: NotRequired[AutoScalingSettingsDescriptionDict]
    replica_provisioned_write_capacity_auto_scaling_settings: NotRequired[AutoScalingSettingsDescriptionDict]
    replica_status: NotRequired[ReplicaStatusReplicaAutoScalingDescriptionOrStr]

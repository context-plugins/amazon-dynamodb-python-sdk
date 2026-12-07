from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_update import AutoScalingSettingsUpdate, AutoScalingSettingsUpdateDict
from .replica_global_secondary_index_auto_scaling_update import (
    ReplicaGlobalSecondaryIndexAutoScalingUpdate,
    ReplicaGlobalSecondaryIndexAutoScalingUpdateDict,
)


class ReplicaAutoScalingUpdate(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The Region where the replica exists."""

    replica_global_secondary_index_updates: Optional[list[ReplicaGlobalSecondaryIndexAutoScalingUpdate]] = Field(
        default=UNSET, alias="ReplicaGlobalSecondaryIndexUpdates"
    )
    """Represents the auto scaling settings of global secondary indexes that will be modified."""

    replica_provisioned_read_capacity_auto_scaling_update: Optional[AutoScalingSettingsUpdate] = Field(
        default=UNSET, alias="ReplicaProvisionedReadCapacityAutoScalingUpdate"
    )


class ReplicaAutoScalingUpdateDict(TypedDict):
    region_name: str
    replica_global_secondary_index_updates: NotRequired[list[ReplicaGlobalSecondaryIndexAutoScalingUpdateDict]]
    replica_provisioned_read_capacity_auto_scaling_update: NotRequired[AutoScalingSettingsUpdateDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_description import AutoScalingSettingsDescription, AutoScalingSettingsDescriptionDict
from .enums.index_status_replica_global_secondary_index_auto_scaling_description import (
    IndexStatusReplicaGlobalSecondaryIndexAutoScalingDescriptionOrStr,
)


class ReplicaGlobalSecondaryIndexAutoScalingDescription(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of the global secondary index."""

    index_status: Optional[IndexStatusReplicaGlobalSecondaryIndexAutoScalingDescriptionOrStr] = Field(
        default=UNSET, alias="IndexStatus"
    )
    """The current state of the replica global secondary index: CREATING - The index is being created. UPDATING - The
    table/index configuration is being updated. The table/index remains available for data operations when UPDATING
    DELETING - The index is being deleted. ACTIVE - The index is ready for use."""

    provisioned_read_capacity_auto_scaling_settings: Optional[AutoScalingSettingsDescription] = Field(
        default=UNSET, alias="ProvisionedReadCapacityAutoScalingSettings"
    )
    provisioned_write_capacity_auto_scaling_settings: Optional[AutoScalingSettingsDescription] = Field(
        default=UNSET, alias="ProvisionedWriteCapacityAutoScalingSettings"
    )


class ReplicaGlobalSecondaryIndexAutoScalingDescriptionDict(TypedDict):
    index_name: NotRequired[str]
    index_status: NotRequired[IndexStatusReplicaGlobalSecondaryIndexAutoScalingDescriptionOrStr]
    provisioned_read_capacity_auto_scaling_settings: NotRequired[AutoScalingSettingsDescriptionDict]
    provisioned_write_capacity_auto_scaling_settings: NotRequired[AutoScalingSettingsDescriptionDict]

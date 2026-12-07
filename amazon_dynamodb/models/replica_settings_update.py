from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_update import AutoScalingSettingsUpdate, AutoScalingSettingsUpdateDict
from .enums.replica_table_class import ReplicaTableClassOrStr
from .replica_global_secondary_index_settings_update import (
    ReplicaGlobalSecondaryIndexSettingsUpdate,
    ReplicaGlobalSecondaryIndexSettingsUpdateDict,
)


class ReplicaSettingsUpdate(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The Region of the replica to be added."""

    replica_provisioned_read_capacity_units: Optional[int] = Field(
        default=UNSET, alias="ReplicaProvisionedReadCapacityUnits"
    )
    """The maximum number of strongly consistent reads consumed per second before DynamoDB returns a
    ThrottlingException. For more information, see Specifying Read and Write Requirements in the Amazon DynamoDB
    Developer Guide."""

    replica_provisioned_read_capacity_auto_scaling_settings_update: Optional[AutoScalingSettingsUpdate] = Field(
        default=UNSET, alias="ReplicaProvisionedReadCapacityAutoScalingSettingsUpdate"
    )
    replica_global_secondary_index_settings_update: Optional[list[ReplicaGlobalSecondaryIndexSettingsUpdate]] = Field(
        default=UNSET, alias="ReplicaGlobalSecondaryIndexSettingsUpdate"
    )
    """Represents the settings of a global secondary index for a global table that will be modified."""

    replica_table_class: Optional[ReplicaTableClassOrStr] = Field(default=UNSET, alias="ReplicaTableClass")
    """Replica-specific table class. If not specified, uses the source table's table class."""


class ReplicaSettingsUpdateDict(TypedDict):
    region_name: str
    replica_provisioned_read_capacity_units: NotRequired[int]
    replica_provisioned_read_capacity_auto_scaling_settings_update: NotRequired[AutoScalingSettingsUpdateDict]
    replica_global_secondary_index_settings_update: NotRequired[list[ReplicaGlobalSecondaryIndexSettingsUpdateDict]]
    replica_table_class: NotRequired[ReplicaTableClassOrStr]

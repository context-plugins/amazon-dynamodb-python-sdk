from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_description import AutoScalingSettingsDescription, AutoScalingSettingsDescriptionDict
from .billing_mode_summary import BillingModeSummary, BillingModeSummaryDict
from .enums.replica_status_replica_settings_description import ReplicaStatusReplicaSettingsDescriptionOrStr
from .replica_global_secondary_index_settings_description import (
    ReplicaGlobalSecondaryIndexSettingsDescription,
    ReplicaGlobalSecondaryIndexSettingsDescriptionDict,
)
from .table_class_summary import TableClassSummary, TableClassSummaryDict


class ReplicaSettingsDescription(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The Region name of the replica."""

    replica_status: Optional[ReplicaStatusReplicaSettingsDescriptionOrStr] = Field(default=UNSET, alias="ReplicaStatus")
    """The current state of the Region: CREATING - The Region is being created. UPDATING - The Region is being updated.
    DELETING - The Region is being deleted. ACTIVE - The Region is ready for use."""

    replica_billing_mode_summary: Optional[BillingModeSummary] = Field(default=UNSET, alias="ReplicaBillingModeSummary")
    replica_provisioned_read_capacity_units: Optional[int] = Field(
        default=UNSET, alias="ReplicaProvisionedReadCapacityUnits"
    )
    """The maximum number of strongly consistent reads consumed per second before DynamoDB returns a
    ThrottlingException. For more information, see Specifying Read and Write Requirements in the Amazon DynamoDB
    Developer Guide."""

    replica_provisioned_read_capacity_auto_scaling_settings: Optional[AutoScalingSettingsDescription] = Field(
        default=UNSET, alias="ReplicaProvisionedReadCapacityAutoScalingSettings"
    )
    replica_provisioned_write_capacity_units: Optional[int] = Field(
        default=UNSET, alias="ReplicaProvisionedWriteCapacityUnits"
    )
    """The maximum number of writes consumed per second before DynamoDB returns a ThrottlingException. For more
    information, see Specifying Read and Write Requirements in the Amazon DynamoDB Developer Guide."""

    replica_provisioned_write_capacity_auto_scaling_settings: Optional[AutoScalingSettingsDescription] = Field(
        default=UNSET, alias="ReplicaProvisionedWriteCapacityAutoScalingSettings"
    )
    replica_global_secondary_index_settings: Optional[list[ReplicaGlobalSecondaryIndexSettingsDescription]] = Field(
        default=UNSET, alias="ReplicaGlobalSecondaryIndexSettings"
    )
    """Replica global secondary index settings for the global table."""

    replica_table_class_summary: Optional[TableClassSummary] = Field(default=UNSET, alias="ReplicaTableClassSummary")


class ReplicaSettingsDescriptionDict(TypedDict):
    region_name: str
    replica_status: NotRequired[ReplicaStatusReplicaSettingsDescriptionOrStr]
    replica_billing_mode_summary: NotRequired[BillingModeSummaryDict]
    replica_provisioned_read_capacity_units: NotRequired[int]
    replica_provisioned_read_capacity_auto_scaling_settings: NotRequired[AutoScalingSettingsDescriptionDict]
    replica_provisioned_write_capacity_units: NotRequired[int]
    replica_provisioned_write_capacity_auto_scaling_settings: NotRequired[AutoScalingSettingsDescriptionDict]
    replica_global_secondary_index_settings: NotRequired[list[ReplicaGlobalSecondaryIndexSettingsDescriptionDict]]
    replica_table_class_summary: NotRequired[TableClassSummaryDict]

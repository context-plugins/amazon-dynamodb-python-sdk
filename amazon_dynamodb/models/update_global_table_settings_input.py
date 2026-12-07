from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_update import AutoScalingSettingsUpdate, AutoScalingSettingsUpdateDict
from .enums.global_table_billing_mode import GlobalTableBillingModeOrStr
from .global_table_global_secondary_index_settings_update import (
    GlobalTableGlobalSecondaryIndexSettingsUpdate,
    GlobalTableGlobalSecondaryIndexSettingsUpdateDict,
)
from .replica_settings_update import ReplicaSettingsUpdate, ReplicaSettingsUpdateDict


class UpdateGlobalTableSettingsInput(SdkBaseModel):
    global_table_name: str = Field(alias="GlobalTableName")
    """The name of the global table"""

    global_table_billing_mode: Optional[GlobalTableBillingModeOrStr] = Field(
        default=UNSET, alias="GlobalTableBillingMode"
    )
    """The billing mode of the global table. If GlobalTableBillingMode is not specified, the global table defaults to
    PROVISIONED capacity billing mode. PROVISIONED - We recommend using PROVISIONED for predictable workloads.
    PROVISIONED sets the billing mode to Provisioned capacity mode. PAY_PER_REQUEST - We recommend using PAY_PER_REQUEST
    for unpredictable workloads. PAY_PER_REQUEST sets the billing mode to On-demand capacity mode."""

    global_table_provisioned_write_capacity_units: Optional[int] = Field(
        default=UNSET, alias="GlobalTableProvisionedWriteCapacityUnits"
    )
    """The maximum number of writes consumed per second before DynamoDB returns a ThrottlingException."""

    global_table_provisioned_write_capacity_auto_scaling_settings_update: Optional[AutoScalingSettingsUpdate] = Field(
        default=UNSET, alias="GlobalTableProvisionedWriteCapacityAutoScalingSettingsUpdate"
    )
    global_table_global_secondary_index_settings_update: Optional[
        list[GlobalTableGlobalSecondaryIndexSettingsUpdate]
    ] = Field(default=UNSET, alias="GlobalTableGlobalSecondaryIndexSettingsUpdate")
    """Represents the settings of a global secondary index for a global table that will be modified."""

    replica_settings_update: Optional[list[ReplicaSettingsUpdate]] = Field(default=UNSET, alias="ReplicaSettingsUpdate")
    """Represents the settings for a global table in a Region that will be modified."""


class UpdateGlobalTableSettingsInputDict(TypedDict):
    global_table_name: str
    global_table_billing_mode: NotRequired[GlobalTableBillingModeOrStr]
    global_table_provisioned_write_capacity_units: NotRequired[int]
    global_table_provisioned_write_capacity_auto_scaling_settings_update: NotRequired[AutoScalingSettingsUpdateDict]
    global_table_global_secondary_index_settings_update: NotRequired[
        list[GlobalTableGlobalSecondaryIndexSettingsUpdateDict]
    ]
    replica_settings_update: NotRequired[list[ReplicaSettingsUpdateDict]]

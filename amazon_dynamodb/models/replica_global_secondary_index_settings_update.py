from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_update import AutoScalingSettingsUpdate, AutoScalingSettingsUpdateDict


class ReplicaGlobalSecondaryIndexSettingsUpdate(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the global secondary index. The name must be unique among all other indexes on this table."""

    provisioned_read_capacity_units: Optional[int] = Field(default=UNSET, alias="ProvisionedReadCapacityUnits")
    """The maximum number of strongly consistent reads consumed per second before DynamoDB returns a
    ThrottlingException."""

    provisioned_read_capacity_auto_scaling_settings_update: Optional[AutoScalingSettingsUpdate] = Field(
        default=UNSET, alias="ProvisionedReadCapacityAutoScalingSettingsUpdate"
    )


class ReplicaGlobalSecondaryIndexSettingsUpdateDict(TypedDict):
    index_name: str
    provisioned_read_capacity_units: NotRequired[int]
    provisioned_read_capacity_auto_scaling_settings_update: NotRequired[AutoScalingSettingsUpdateDict]

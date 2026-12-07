from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_update import AutoScalingSettingsUpdate, AutoScalingSettingsUpdateDict


class GlobalTableGlobalSecondaryIndexSettingsUpdate(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the global secondary index. The name must be unique among all other indexes on this table."""

    provisioned_write_capacity_units: Optional[int] = Field(default=UNSET, alias="ProvisionedWriteCapacityUnits")
    """The maximum number of writes consumed per second before DynamoDB returns a ThrottlingException."""

    provisioned_write_capacity_auto_scaling_settings_update: Optional[AutoScalingSettingsUpdate] = Field(
        default=UNSET, alias="ProvisionedWriteCapacityAutoScalingSettingsUpdate"
    )


class GlobalTableGlobalSecondaryIndexSettingsUpdateDict(TypedDict):
    index_name: str
    provisioned_write_capacity_units: NotRequired[int]
    provisioned_write_capacity_auto_scaling_settings_update: NotRequired[AutoScalingSettingsUpdateDict]

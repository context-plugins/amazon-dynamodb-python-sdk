from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_update import AutoScalingSettingsUpdate, AutoScalingSettingsUpdateDict


class ReplicaGlobalSecondaryIndexAutoScalingUpdate(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of the global secondary index."""

    provisioned_read_capacity_auto_scaling_update: Optional[AutoScalingSettingsUpdate] = Field(
        default=UNSET, alias="ProvisionedReadCapacityAutoScalingUpdate"
    )


class ReplicaGlobalSecondaryIndexAutoScalingUpdateDict(TypedDict):
    index_name: NotRequired[str]
    provisioned_read_capacity_auto_scaling_update: NotRequired[AutoScalingSettingsUpdateDict]

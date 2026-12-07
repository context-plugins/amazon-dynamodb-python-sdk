from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_policy_description import AutoScalingPolicyDescription, AutoScalingPolicyDescriptionDict


class AutoScalingSettingsDescription(SdkBaseModel):
    minimum_units: Optional[int] = Field(default=UNSET, alias="MinimumUnits")
    """The minimum capacity units that a global table or global secondary index should be scaled down to."""

    maximum_units: Optional[int] = Field(default=UNSET, alias="MaximumUnits")
    """The maximum capacity units that a global table or global secondary index should be scaled up to."""

    auto_scaling_disabled: Optional[bool] = Field(default=UNSET, alias="AutoScalingDisabled")
    """Disabled auto scaling for this global table or global secondary index."""

    auto_scaling_role_arn: Optional[str] = Field(default=UNSET, alias="AutoScalingRoleArn")
    """Role ARN used for configuring the auto scaling policy."""

    scaling_policies: Optional[list[AutoScalingPolicyDescription]] = Field(default=UNSET, alias="ScalingPolicies")
    """Information about the scaling policies."""


class AutoScalingSettingsDescriptionDict(TypedDict):
    minimum_units: NotRequired[int]
    maximum_units: NotRequired[int]
    auto_scaling_disabled: NotRequired[bool]
    auto_scaling_role_arn: NotRequired[str]
    scaling_policies: NotRequired[list[AutoScalingPolicyDescriptionDict]]

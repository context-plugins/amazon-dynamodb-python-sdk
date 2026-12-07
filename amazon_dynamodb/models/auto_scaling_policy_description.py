from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_target_tracking_scaling_policy_configuration_description import (
    AutoScalingTargetTrackingScalingPolicyConfigurationDescription,
    AutoScalingTargetTrackingScalingPolicyConfigurationDescriptionDict,
)


class AutoScalingPolicyDescription(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The name of the scaling policy."""

    target_tracking_scaling_policy_configuration: Optional[
        AutoScalingTargetTrackingScalingPolicyConfigurationDescription
    ] = Field(default=UNSET, alias="TargetTrackingScalingPolicyConfiguration")


class AutoScalingPolicyDescriptionDict(TypedDict):
    policy_name: NotRequired[str]
    target_tracking_scaling_policy_configuration: NotRequired[
        AutoScalingTargetTrackingScalingPolicyConfigurationDescriptionDict
    ]

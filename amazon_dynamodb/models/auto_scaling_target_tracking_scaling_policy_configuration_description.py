from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoScalingTargetTrackingScalingPolicyConfigurationDescription(SdkBaseModel):
    disable_scale_in: Optional[bool] = Field(default=UNSET, alias="DisableScaleIn")
    """Indicates whether scale in by the target tracking policy is disabled. If the value is true, scale in is disabled
    and the target tracking policy won't remove capacity from the scalable resource. Otherwise, scale in is enabled and
    the target tracking policy can remove capacity from the scalable resource. The default value is false."""

    scale_in_cooldown: Optional[int] = Field(default=UNSET, alias="ScaleInCooldown")
    """The amount of time, in seconds, after a scale in activity completes before another scale in activity can start.
    The cooldown period is used to block subsequent scale in requests until it has expired. You should scale in
    conservatively to protect your application's availability. However, if another alarm triggers a scale out policy
    during the cooldown period after a scale-in, application auto scaling scales out your scalable target
    immediately."""

    scale_out_cooldown: Optional[int] = Field(default=UNSET, alias="ScaleOutCooldown")
    """The amount of time, in seconds, after a scale out activity completes before another scale out activity can start.
    While the cooldown period is in effect, the capacity that has been added by the previous scale out event that
    initiated the cooldown is calculated as part of the desired capacity for the next scale out. You should continuously
    (but not excessively) scale out."""

    target_value: float = Field(alias="TargetValue")
    """The target value for the metric. The range is 8.515920e-109 to 1.174271e+108 (Base 10) or 2e-360 to 2e360 (Base
    2)."""


class AutoScalingTargetTrackingScalingPolicyConfigurationDescriptionDict(TypedDict):
    disable_scale_in: NotRequired[bool]
    scale_in_cooldown: NotRequired[int]
    scale_out_cooldown: NotRequired[int]
    target_value: float

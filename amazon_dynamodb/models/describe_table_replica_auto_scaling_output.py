from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_auto_scaling_description import TableAutoScalingDescription, TableAutoScalingDescriptionDict


class DescribeTableReplicaAutoScalingOutput(SdkBaseModel):
    table_auto_scaling_description: Optional[TableAutoScalingDescription] = Field(
        default=UNSET, alias="TableAutoScalingDescription"
    )


class DescribeTableReplicaAutoScalingOutputDict(TypedDict):
    table_auto_scaling_description: NotRequired[TableAutoScalingDescriptionDict]

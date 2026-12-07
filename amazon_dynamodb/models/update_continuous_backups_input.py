from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .point_in_time_recovery_specification import PointInTimeRecoverySpecification, PointInTimeRecoverySpecificationDict


class UpdateContinuousBackupsInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter."""

    point_in_time_recovery_specification: PointInTimeRecoverySpecification = Field(
        alias="PointInTimeRecoverySpecification"
    )


class UpdateContinuousBackupsInputDict(TypedDict):
    table_name: str
    point_in_time_recovery_specification: PointInTimeRecoverySpecificationDict

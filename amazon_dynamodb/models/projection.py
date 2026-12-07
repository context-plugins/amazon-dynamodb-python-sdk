from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.projection_type import ProjectionTypeOrStr


class Projection(SdkBaseModel):
    projection_type: Optional[ProjectionTypeOrStr] = Field(default=UNSET, alias="ProjectionType")
    """The set of attributes that are projected into the index: KEYS_ONLY - Only the index and primary keys are
    projected into the index. INCLUDE - In addition to the attributes described in KEYS_ONLY, the secondary index will
    include other non-key attributes that you specify. ALL - All of the table attributes are projected into the index.
    When using the DynamoDB console, ALL is selected by default."""

    non_key_attributes: Optional[list[str]] = Field(default=UNSET, alias="NonKeyAttributes")
    """Represents the non-key attribute names which will be projected into the index. For global and local secondary
    indexes, the total count of NonKeyAttributes summed across all of the secondary indexes, must not exceed 100. If you
    project the same attribute into two different indexes, this counts as two distinct attributes when determining the
    total. This limit only applies when you specify the ProjectionType of INCLUDE. You still can specify the
    ProjectionType of ALL to project all attributes from the source table, even if the table has more than 100
    attributes."""


class ProjectionDict(TypedDict):
    projection_type: NotRequired[ProjectionTypeOrStr]
    non_key_attributes: NotRequired[list[str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.return_values_on_condition_check_failure import ReturnValuesOnConditionCheckFailureOrStr


class BatchStatementRequest(SdkBaseModel):
    statement: str = Field(alias="Statement")
    """A valid PartiQL statement."""

    parameters: Optional[list[AttributeValue]] = Field(default=UNSET, alias="Parameters")
    """The parameters associated with a PartiQL statement in the batch request."""

    consistent_read: Optional[bool] = Field(default=UNSET, alias="ConsistentRead")
    """The read consistency of the PartiQL batch request."""

    return_values_on_condition_check_failure: Optional[ReturnValuesOnConditionCheckFailureOrStr] = Field(
        default=UNSET, alias="ReturnValuesOnConditionCheckFailure"
    )
    """An optional parameter that returns the item attributes for a PartiQL batch request operation that failed a
    condition check. There is no additional cost associated with requesting a return value aside from the small network
    and processing overhead of receiving a larger response. No read capacity units are consumed."""


class BatchStatementRequestDict(TypedDict):
    statement: str
    parameters: NotRequired[list[AttributeValueDict]]
    consistent_read: NotRequired[bool]
    return_values_on_condition_check_failure: NotRequired[ReturnValuesOnConditionCheckFailureOrStr]

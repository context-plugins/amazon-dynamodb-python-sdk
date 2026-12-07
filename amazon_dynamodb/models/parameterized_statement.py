from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.return_values_on_condition_check_failure_parameterized_statement import (
    ReturnValuesOnConditionCheckFailureParameterizedStatementOrStr,
)


class ParameterizedStatement(SdkBaseModel):
    statement: str = Field(alias="Statement")
    """A PartiQL statement that uses parameters."""

    parameters: Optional[list[AttributeValue]] = Field(default=UNSET, alias="Parameters")
    """The parameter values."""

    return_values_on_condition_check_failure: Optional[
        ReturnValuesOnConditionCheckFailureParameterizedStatementOrStr
    ] = Field(default=UNSET, alias="ReturnValuesOnConditionCheckFailure")
    """An optional parameter that returns the item attributes for a PartiQL ParameterizedStatement operation that failed
    a condition check. There is no additional cost associated with requesting a return value aside from the small
    network and processing overhead of receiving a larger response. No read capacity units are consumed."""


class ParameterizedStatementDict(TypedDict):
    statement: str
    parameters: NotRequired[list[AttributeValueDict]]
    return_values_on_condition_check_failure: NotRequired[
        ReturnValuesOnConditionCheckFailureParameterizedStatementOrStr
    ]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnValuesOnConditionCheckFailureUpdate(str, Enum):
    """Use ReturnValuesOnConditionCheckFailure to get the item attributes if the Update condition fails. For
    ReturnValuesOnConditionCheckFailure, the valid values are: NONE and ALL_OLD."""

    ALL_OLD = "ALL_OLD"
    NONE = "NONE"

    __str__ = str.__str__


ReturnValuesOnConditionCheckFailureUpdateOrStr: TypeAlias = Annotated[
    ReturnValuesOnConditionCheckFailureUpdate | str, open_enum_validator(ReturnValuesOnConditionCheckFailureUpdate)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnValuesOnConditionCheckFailureDelete(str, Enum):
    """Use ReturnValuesOnConditionCheckFailure to get the item attributes if the Delete condition fails. For
    ReturnValuesOnConditionCheckFailure, the valid values are: NONE and ALL_OLD."""

    ALL_OLD = "ALL_OLD"
    NONE = "NONE"

    __str__ = str.__str__


ReturnValuesOnConditionCheckFailureDeleteOrStr: TypeAlias = Annotated[
    ReturnValuesOnConditionCheckFailureDelete | str, open_enum_validator(ReturnValuesOnConditionCheckFailureDelete)
]

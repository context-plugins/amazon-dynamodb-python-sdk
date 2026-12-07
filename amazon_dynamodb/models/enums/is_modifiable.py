from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IsModifiable(str, Enum):
    """Whether the customer is allowed to modify the parameter."""

    TRUE = "TRUE"
    FALSE = "FALSE"
    CONDITIONAL = "CONDITIONAL"

    __str__ = str.__str__


IsModifiableOrStr: TypeAlias = Annotated[IsModifiable | str, open_enum_validator(IsModifiable)]

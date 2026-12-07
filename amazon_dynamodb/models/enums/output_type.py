from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputType(str, Enum):
    ERROR = "ERROR"
    CONDITION_CHECK_FAILURE = "CONDITION_CHECK_FAILURE"

    __str__ = str.__str__


OutputTypeOrStr: TypeAlias = Annotated[OutputType | str, open_enum_validator(OutputType)]

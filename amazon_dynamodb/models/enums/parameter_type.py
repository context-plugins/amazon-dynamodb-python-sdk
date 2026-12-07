from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParameterType(str, Enum):
    """Determines whether the parameter can be applied to any nodes, or only nodes of a particular type."""

    DEFAULT = "DEFAULT"
    NODE_TYPE_SPECIFIC = "NODE_TYPE_SPECIFIC"

    __str__ = str.__str__


ParameterTypeOrStr: TypeAlias = Annotated[ParameterType | str, open_enum_validator(ParameterType)]

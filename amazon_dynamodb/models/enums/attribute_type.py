from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeType(str, Enum):
    """The data type for the attribute, where: S - the attribute is of type String N - the attribute is of type Number B
    - the attribute is of type Binary"""

    S = "S"
    N = "N"
    B = "B"

    __str__ = str.__str__


AttributeTypeOrStr: TypeAlias = Annotated[AttributeType | str, open_enum_validator(AttributeType)]

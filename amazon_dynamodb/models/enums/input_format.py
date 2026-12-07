from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputFormat(str, Enum):
    """The format of the input objects. DYNAMODB_JSON uses JSON Lines, with one JSON record per line. ION uses a
    sequence of Ion structs."""

    DYNAMODB_JSON = "DYNAMODB_JSON"
    ION = "ION"

    __str__ = str.__str__


InputFormatOrStr: TypeAlias = Annotated[InputFormat | str, open_enum_validator(InputFormat)]

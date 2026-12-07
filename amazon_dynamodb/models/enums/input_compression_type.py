from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputCompressionType(str, Enum):
    """The compression type of the input objects. Valid values are GZIP, ZSTD, and NONE. If you don't specify a value,
    DynamoDB uses NONE."""

    GZIP = "GZIP"
    ZSTD = "ZSTD"
    NONE = "NONE"

    __str__ = str.__str__


InputCompressionTypeOrStr: TypeAlias = Annotated[InputCompressionType | str, open_enum_validator(InputCompressionType)]

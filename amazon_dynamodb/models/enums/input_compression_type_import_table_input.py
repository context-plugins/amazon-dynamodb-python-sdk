from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputCompressionTypeImportTableInput(str, Enum):
    """Type of compression to be used on the input coming from the imported table."""

    GZIP = "GZIP"
    ZSTD = "ZSTD"
    NONE = "NONE"

    __str__ = str.__str__


InputCompressionTypeImportTableInputOrStr: TypeAlias = Annotated[
    InputCompressionTypeImportTableInput | str, open_enum_validator(InputCompressionTypeImportTableInput)
]

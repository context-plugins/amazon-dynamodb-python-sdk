from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputFormatImportTableInput(str, Enum):
    """The format of the source data. Valid values for ImportFormat are CSV, DYNAMODB_JSON or ION."""

    DYNAMODB_JSON = "DYNAMODB_JSON"
    ION = "ION"
    CSV = "CSV"

    __str__ = str.__str__


InputFormatImportTableInputOrStr: TypeAlias = Annotated[
    InputFormatImportTableInput | str, open_enum_validator(InputFormatImportTableInput)
]

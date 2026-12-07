from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputFormatImportSummary(str, Enum):
    """The format of the source data. Valid values are CSV, DYNAMODB_JSON or ION."""

    DYNAMODB_JSON = "DYNAMODB_JSON"
    ION = "ION"
    CSV = "CSV"

    __str__ = str.__str__


InputFormatImportSummaryOrStr: TypeAlias = Annotated[
    InputFormatImportSummary | str, open_enum_validator(InputFormatImportSummary)
]

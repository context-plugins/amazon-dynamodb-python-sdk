from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportFormat(str, Enum):
    """The format of the exported data. Valid values for ExportFormat are DYNAMODB_JSON or ION."""

    DYNAMODB_JSON = "DYNAMODB_JSON"
    ION = "ION"

    __str__ = str.__str__


ExportFormatOrStr: TypeAlias = Annotated[ExportFormat | str, open_enum_validator(ExportFormat)]

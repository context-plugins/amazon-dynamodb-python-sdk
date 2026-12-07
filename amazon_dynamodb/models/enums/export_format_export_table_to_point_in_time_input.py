from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportFormatExportTableToPointInTimeInput(str, Enum):
    """The format for the exported data. Valid values for ExportFormat are DYNAMODB_JSON or ION."""

    DYNAMODB_JSON = "DYNAMODB_JSON"
    ION = "ION"

    __str__ = str.__str__


ExportFormatExportTableToPointInTimeInputOrStr: TypeAlias = Annotated[
    ExportFormatExportTableToPointInTimeInput | str, open_enum_validator(ExportFormatExportTableToPointInTimeInput)
]

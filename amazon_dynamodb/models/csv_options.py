from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CsvOptions(SdkBaseModel):
    delimiter: Optional[str] = Field(default=UNSET, alias="Delimiter")
    """The delimiter used for separating items in the CSV file being imported."""

    header_list: Optional[list[str]] = Field(default=UNSET, alias="HeaderList")
    """List of the headers used to specify a common header for all source CSV files being imported. If this field is
    specified then the first line of each CSV file is treated as data instead of the header. If this field is not
    specified the the first line of each CSV file is treated as the header."""


class CsvOptionsDict(TypedDict):
    delimiter: NotRequired[str]
    header_list: NotRequired[list[str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .csv_options import CsvOptions, CsvOptionsDict


class InputFormatOptions(SdkBaseModel):
    csv: Optional[CsvOptions] = Field(default=UNSET, alias="Csv")


class InputFormatOptionsDict(TypedDict):
    csv: NotRequired[CsvOptionsDict]

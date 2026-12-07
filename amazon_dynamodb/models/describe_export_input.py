from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeExportInput(SdkBaseModel):
    export_arn: str = Field(alias="ExportArn")
    """The Amazon Resource Name (ARN) associated with the export."""


class DescribeExportInputDict(TypedDict):
    export_arn: str

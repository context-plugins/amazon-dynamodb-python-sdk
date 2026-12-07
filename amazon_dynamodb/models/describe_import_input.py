from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeImportInput(SdkBaseModel):
    import_arn: str = Field(alias="ImportArn")
    """The Amazon Resource Name (ARN) associated with the table you're importing to."""


class DescribeImportInputDict(TypedDict):
    import_arn: str

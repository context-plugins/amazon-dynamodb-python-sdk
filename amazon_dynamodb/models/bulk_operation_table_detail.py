from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BulkOperationTableDetail(SdkBaseModel):
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name or ARN of the table associated with the bulk operation."""

    table_id: Optional[str] = Field(default=UNSET, alias="TableId")
    """The unique identifier of the table associated with the bulk operation."""


class BulkOperationTableDetailDict(TypedDict):
    table_name: NotRequired[str]
    table_id: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .batch_statement_error import BatchStatementError, BatchStatementErrorDict


class BatchStatementResponse(SdkBaseModel):
    error: Optional[BatchStatementError] = Field(default=UNSET, alias="Error")
    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The table name associated with a failed PartiQL batch statement."""

    item: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="Item")
    """A DynamoDB item associated with a BatchStatementResponse"""


class BatchStatementResponseDict(TypedDict):
    error: NotRequired[BatchStatementErrorDict]
    table_name: NotRequired[str]
    item: NotRequired[dict[str, AttributeValueDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.table_class_table_class_summary import TableClassTableClassSummaryOrStr


class TableClassSummaryAmazonDynamoDbTablesApi(SdkBaseModel):
    table_class: Optional[TableClassTableClassSummaryOrStr] = Field(default=UNSET, alias="TableClass")
    """The table class of the specified table. Valid values are STANDARD and STANDARD_INFREQUENT_ACCESS."""

    last_update_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateDateTime")
    """The date and time at which the table class was last updated."""


class TableClassSummaryAmazonDynamoDbTablesApiDict(TypedDict):
    table_class: NotRequired[TableClassTableClassSummaryOrStr]
    last_update_date_time: NotRequired[RFC3339DateTime]

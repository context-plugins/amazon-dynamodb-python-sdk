from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_dynamo_db_bulk_operation_api import StatusAmazonDynamoDbBulkOperationApiOrStr


class DaxSseDescription(SdkBaseModel):
    status: Optional[StatusAmazonDynamoDbBulkOperationApiOrStr] = Field(default=UNSET, alias="Status")
    """The current state of server-side encryption: ENABLING - Server-side encryption is being enabled. ENABLED -
    Server-side encryption is enabled. DISABLING - Server-side encryption is being disabled. DISABLED - Server-side
    encryption is disabled."""


class DaxSseDescriptionDict(TypedDict):
    status: NotRequired[StatusAmazonDynamoDbBulkOperationApiOrStr]

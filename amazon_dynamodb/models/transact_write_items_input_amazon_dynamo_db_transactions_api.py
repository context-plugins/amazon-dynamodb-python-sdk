from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.return_consumed_capacity_transact_write_items_input import (
    ReturnConsumedCapacityTransactWriteItemsInputOrStr,
)
from .enums.return_item_collection_metrics_amazon_dynamo_db_bulk_operation_api import (
    ReturnItemCollectionMetricsAmazonDynamoDbBulkOperationApiOrStr,
)
from .transact_write_item import TransactWriteItem, TransactWriteItemDict


class TransactWriteItemsInputAmazonDynamoDbTransactionsApi(SdkBaseModel):
    transact_items: list[TransactWriteItem] = Field(alias="TransactItems")
    """An ordered array of up to 100 TransactWriteItem objects, each of which contains a ConditionCheck, Put, Update, or
    Delete object. These can operate on items in different tables, but the tables must reside in the same Amazon Web
    Services account and Region, and no two of them can operate on the same item."""

    return_consumed_capacity: Optional[ReturnConsumedCapacityTransactWriteItemsInputOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    return_item_collection_metrics: Optional[ReturnItemCollectionMetricsAmazonDynamoDbBulkOperationApiOrStr] = Field(
        default=UNSET, alias="ReturnItemCollectionMetrics"
    )
    """Determines whether item collection metrics are returned. If set to SIZE, the response includes statistics about
    item collections (if any), that were modified during the operation and are returned in the response. If set to NONE
    (the default), no statistics are returned."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """Providing a ClientRequestToken makes the call to TransactWriteItems idempotent, meaning that multiple identical
    calls have the same effect as one single call. Although multiple identical calls using the same client request token
    produce the same result on the server (no side effects), the responses to the calls might not be the same. If the
    ReturnConsumedCapacity parameter is set, then the initial TransactWriteItems call returns the amount of write
    capacity units consumed in making the changes. Subsequent TransactWriteItems calls with the same client token return
    the number of read capacity un"""


class TransactWriteItemsInputAmazonDynamoDbTransactionsApiDict(TypedDict):
    transact_items: list[TransactWriteItemDict]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityTransactWriteItemsInputOrStr]
    return_item_collection_metrics: NotRequired[ReturnItemCollectionMetricsAmazonDynamoDbBulkOperationApiOrStr]
    client_request_token: NotRequired[str]

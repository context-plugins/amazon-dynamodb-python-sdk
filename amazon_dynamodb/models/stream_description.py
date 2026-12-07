from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.stream_status import StreamStatusOrStr
from .enums.stream_view_type_amazon_dynamo_db_operations_api import StreamViewTypeAmazonDynamoDbOperationsApiOrStr
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .shard import Shard, ShardDict


class StreamDescription(SdkBaseModel):
    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamArn")
    """The Amazon Resource Name (ARN) for the stream."""

    stream_label: Optional[str] = Field(default=UNSET, alias="StreamLabel")
    """A timestamp, in ISO 8601 format, for this stream. Note that LatestStreamLabel is not a unique identifier for the
    stream, because it is possible that a stream from another table might have the same timestamp. However, the
    combination of the following three elements is guaranteed to be unique: the Amazon Web Services customer ID. the
    table name the StreamLabel"""

    stream_status: Optional[StreamStatusOrStr] = Field(default=UNSET, alias="StreamStatus")
    """Indicates the current status of the stream: ENABLING - Streams is currently being enabled on the DynamoDB table.
    ENABLED - the stream is enabled. DISABLING - Streams is currently being disabled on the DynamoDB table. DISABLED -
    the stream is disabled."""

    stream_view_type: Optional[StreamViewTypeAmazonDynamoDbOperationsApiOrStr] = Field(
        default=UNSET, alias="StreamViewType"
    )
    """Indicates the format of the records within this stream: KEYS_ONLY - only the key attributes of items that were
    modified in the DynamoDB table. NEW_IMAGE - entire items from the table, as they appeared after they were modified.
    OLD_IMAGE - entire items from the table, as they appeared before they were modified. NEW_AND_OLD_IMAGES - both the
    new and the old images of the items from the table."""

    creation_request_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationRequestDateTime")
    """The date and time when the request to create this stream was issued."""

    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The DynamoDB table with which the stream is associated."""

    key_schema: Optional[list[KeySchemaElement]] = Field(default=UNSET, alias="KeySchema")
    """The key attribute(s) of the stream's DynamoDB table."""

    shards: Optional[list[Shard]] = Field(default=UNSET, alias="Shards")
    """The shards that comprise the stream."""

    last_evaluated_shard_id: Optional[str] = Field(default=UNSET, alias="LastEvaluatedShardId")
    """The shard ID of the item where the operation stopped, inclusive of the previous result set. Use this value to
    start a new operation, excluding this value in the new request. If LastEvaluatedShardId is empty, then the "last
    page" of results has been processed and there is currently no more data to be retrieved. If LastEvaluatedShardId is
    not empty, it does not necessarily mean that there is more data in the result set. The only way to know when you
    have reached the end of the result set is when LastEvaluatedShardId is empty."""


class StreamDescriptionDict(TypedDict):
    stream_arn: NotRequired[str]
    stream_label: NotRequired[str]
    stream_status: NotRequired[StreamStatusOrStr]
    stream_view_type: NotRequired[StreamViewTypeAmazonDynamoDbOperationsApiOrStr]
    creation_request_date_time: NotRequired[RFC3339DateTime]
    table_name: NotRequired[str]
    key_schema: NotRequired[list[KeySchemaElementDict]]
    shards: NotRequired[list[ShardDict]]
    last_evaluated_shard_id: NotRequired[str]

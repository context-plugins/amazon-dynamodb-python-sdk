<!-- Generated file — do not edit; regenerated with the SDK. -->

# StreamsKinesis — operations

Accessor: `client.streams_kinesis` · Source: `amazon_dynamodb/apis/streams_kinesis.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.streams_kinesis.describe_kinesis_streaming_destination

- **Route**: `POST /#DescribeKinesisStreamingDestination`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_kinesis_streaming_destination(x_amz_target: XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeKinesisStreamingDestinationErrorBody]`
- **Error**: `DescribeKinesisStreamingDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_streams_kinesis_api.py` |
| `DescribeKinesisStreamingDestinationErrorBody` | `amazon_dynamodb/errors/describe_kinesis_streaming_destination_error.py` |

### client.streams_kinesis.disable_kinesis_streaming_destination

- **Route**: `POST /#DisableKinesisStreamingDestination`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_kinesis_streaming_destination(x_amz_target: XAmzTargetDisableKinesisStreamingDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableKinesisStreamingDestinationErrorBody]`
- **Error**: `DisableKinesisStreamingDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableKinesisStreamingDestinationOrStr` | `amazon_dynamodb/models/enums/x_amz_target_disable_kinesis_streaming_destination.py` |
| `DisableKinesisStreamingDestinationErrorBody` | `amazon_dynamodb/errors/disable_kinesis_streaming_destination_error.py` |

### client.streams_kinesis.enable_kinesis_streaming_destination

- **Route**: `POST /#EnableKinesisStreamingDestination`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_kinesis_streaming_destination(x_amz_target: XAmzTargetEnableKinesisStreamingDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableKinesisStreamingDestinationErrorBody]`
- **Error**: `EnableKinesisStreamingDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableKinesisStreamingDestinationOrStr` | `amazon_dynamodb/models/enums/x_amz_target_enable_kinesis_streaming_destination.py` |
| `EnableKinesisStreamingDestinationErrorBody` | `amazon_dynamodb/errors/enable_kinesis_streaming_destination_error.py` |

### client.streams_kinesis.update_kinesis_streaming_destination

- **Route**: `POST /#UpdateKinesisStreamingDestination`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_kinesis_streaming_destination(x_amz_target: XAmzTargetUpdateKinesisStreamingDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateKinesisStreamingDestinationErrorBody]`
- **Error**: `UpdateKinesisStreamingDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateKinesisStreamingDestinationOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_kinesis_streaming_destination.py` |
| `UpdateKinesisStreamingDestinationErrorBody` | `amazon_dynamodb/errors/update_kinesis_streaming_destination_error.py` |


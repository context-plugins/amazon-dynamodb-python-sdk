<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_dynamodb/apis/operations.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.decrease_replication_factor2

- **Route**: `POST /#DecreaseReplicationFactor`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def decrease_replication_factor2(x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DecreaseReplicationFactor2ErrorBody]`
- **Error**: `DecreaseReplicationFactor2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDecreaseReplicationFactorOrStr` | `amazon_dynamodb/models/enums/x_amz_target_decrease_replication_factor.py` |
| `DecreaseReplicationFactor2ErrorBody` | `amazon_dynamodb/errors/decrease_replication_factor2_error.py` |

### client.operations.describe_default_parameters

- **Route**: `POST /#DescribeDefaultParameters`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_default_parameters(x_amz_target: XAmzTargetDescribeDefaultParametersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDefaultParametersErrorBody]`
- **Error**: `DescribeDefaultParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDefaultParametersOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_default_parameters.py` |
| `DescribeDefaultParametersErrorBody` | `amazon_dynamodb/errors/describe_default_parameters_error.py` |

### client.operations.describe_events

- **Route**: `POST /#DescribeEvents`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_events(x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventsErrorBody]`
- **Error**: `DescribeEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_events.py` |
| `DescribeEventsErrorBody` | `amazon_dynamodb/errors/describe_events_error.py` |

### client.operations.describe_parameters

- **Route**: `POST /#DescribeParameters`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_parameters(x_amz_target: XAmzTargetDescribeParametersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeParametersErrorBody]`
- **Error**: `DescribeParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeParametersOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_parameters.py` |
| `DescribeParametersErrorBody` | `amazon_dynamodb/errors/describe_parameters_error.py` |

### client.operations.describe_stream

- **Route**: `POST /#DescribeStream`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def describe_stream(x_amz_target: XAmzTargetDescribeStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeStreamErrorBody]`
- **Error**: `DescribeStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeStreamOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_stream.py` |
| `DescribeStreamErrorBody` | `amazon_dynamodb/errors/describe_stream_error.py` |

### client.operations.get_records

- **Route**: `POST /#GetRecords`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_records(x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRecordsErrorBody]`
- **Error**: `GetRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRecordsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_get_records.py` |
| `GetRecordsErrorBody` | `amazon_dynamodb/errors/get_records_error.py` |

### client.operations.get_shard_iterator

- **Route**: `POST /#GetShardIterator`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_shard_iterator(x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetShardIteratorErrorBody]`
- **Error**: `GetShardIteratorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetShardIteratorOrStr` | `amazon_dynamodb/models/enums/x_amz_target_get_shard_iterator.py` |
| `GetShardIteratorErrorBody` | `amazon_dynamodb/errors/get_shard_iterator_error.py` |

### client.operations.increase_replication_factor2

- **Route**: `POST /#IncreaseReplicationFactor`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def increase_replication_factor2(x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IncreaseReplicationFactor2ErrorBody]`
- **Error**: `IncreaseReplicationFactor2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetIncreaseReplicationFactorOrStr` | `amazon_dynamodb/models/enums/x_amz_target_increase_replication_factor.py` |
| `IncreaseReplicationFactor2ErrorBody` | `amazon_dynamodb/errors/increase_replication_factor2_error.py` |

### client.operations.list_streams

- **Route**: `POST /#ListStreams`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_streams(x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStreamsErrorBody]`
- **Error**: `ListStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListStreamsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_list_streams.py` |
| `ListStreamsErrorBody` | `amazon_dynamodb/errors/list_streams_error.py` |

### client.operations.reboot_node2

- **Route**: `POST /#RebootNode`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def reboot_node2(x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootNode2ErrorBody]`
- **Error**: `RebootNode2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRebootNodeOrStr` | `amazon_dynamodb/models/enums/x_amz_target_reboot_node.py` |
| `RebootNode2ErrorBody` | `amazon_dynamodb/errors/reboot_node2_error.py` |

### client.operations.search_vectors

- **Route**: `POST /#SearchVectors`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_vectors(x_amz_target: XAmzTargetSearchVectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SearchVectorsErrorBody]`
- **Error**: `SearchVectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSearchVectorsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_search_vectors.py` |
| `SearchVectorsErrorBody` | `amazon_dynamodb/errors/search_vectors_error.py` |

### client.operations.start_bulk_put_items

- **Route**: `POST /#StartBulkPutItems`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_bulk_put_items(x_amz_target: XAmzTargetStartBulkPutItemsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartBulkPutItemsErrorBody]`
- **Error**: `StartBulkPutItemsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartBulkPutItemsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_start_bulk_put_items.py` |
| `StartBulkPutItemsErrorBody` | `amazon_dynamodb/errors/start_bulk_put_items_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_dynamodb/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_dynamodb/errors/untag_resource_error.py` |


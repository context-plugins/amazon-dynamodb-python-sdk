<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ttl — operations

Accessor: `client.ttl` · Source: `amazon_dynamodb/apis/ttl.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ttl.describe_time_to_live

- **Route**: `POST /#DescribeTimeToLive`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_time_to_live(x_amz_target: XAmzTargetAmazonDynamoDbTtlApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTimeToLiveErrorBody]`
- **Error**: `DescribeTimeToLiveErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbTtlApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_ttl_api.py` |
| `DescribeTimeToLiveErrorBody` | `amazon_dynamodb/errors/describe_time_to_live_error.py` |

### client.ttl.update_time_to_live

- **Route**: `POST /#UpdateTimeToLive`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_time_to_live(x_amz_target: XAmzTargetUpdateTimeToLiveOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTimeToLiveErrorBody]`
- **Error**: `UpdateTimeToLiveErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTimeToLiveOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_time_to_live.py` |
| `UpdateTimeToLiveErrorBody` | `amazon_dynamodb/errors/update_time_to_live_error.py` |


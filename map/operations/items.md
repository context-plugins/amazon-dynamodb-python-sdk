<!-- Generated file — do not edit; regenerated with the SDK. -->

# Items — operations

Accessor: `client.items` · Source: `amazon_dynamodb/apis/items.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.items.batch_get_item2

- **Route**: `POST /#BatchGetItem`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_item2(x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetItem2ErrorBody]`
- **Error**: `BatchGetItem2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetItemOrStr` | `amazon_dynamodb/models/enums/x_amz_target_batch_get_item.py` |
| `BatchGetItem2ErrorBody` | `amazon_dynamodb/errors/batch_get_item2_error.py` |

### client.items.delete_item

- **Route**: `POST /#DeleteItem`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_item(x_amz_target: XAmzTargetDeleteItemOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteItemErrorBody]`
- **Error**: `DeleteItemErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteItemOrStr` | `amazon_dynamodb/models/enums/x_amz_target_delete_item.py` |
| `DeleteItemErrorBody` | `amazon_dynamodb/errors/delete_item_error.py` |

### client.items.get_item

- **Route**: `POST /#GetItem`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_item(x_amz_target: XAmzTargetGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetItemErrorBody]`
- **Error**: `GetItemErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetItemOrStr` | `amazon_dynamodb/models/enums/x_amz_target_get_item.py` |
| `GetItemErrorBody` | `amazon_dynamodb/errors/get_item_error.py` |

### client.items.put_item

- **Route**: `POST /#PutItem`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_item(x_amz_target: XAmzTargetPutItemOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutItemErrorBody]`
- **Error**: `PutItemErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutItemOrStr` | `amazon_dynamodb/models/enums/x_amz_target_put_item.py` |
| `PutItemErrorBody` | `amazon_dynamodb/errors/put_item_error.py` |

### client.items.update_item

- **Route**: `POST /#UpdateItem`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_item(x_amz_target: XAmzTargetUpdateItemOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateItemErrorBody]`
- **Error**: `UpdateItemErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateItemOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_item.py` |
| `UpdateItemErrorBody` | `amazon_dynamodb/errors/update_item_error.py` |


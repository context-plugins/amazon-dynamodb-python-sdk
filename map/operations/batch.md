<!-- Generated file — do not edit; regenerated with the SDK. -->

# Batch — operations

Accessor: `client.batch` · Source: `amazon_dynamodb/apis/batch.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.batch.batch_execute_statement

- **Route**: `POST /#BatchExecuteStatement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_execute_statement(x_amz_target: XAmzTargetAmazonDynamoDbBatchApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchExecuteStatementErrorBody]`
- **Error**: `BatchExecuteStatementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbBatchApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_batch_api.py` |
| `BatchExecuteStatementErrorBody` | `amazon_dynamodb/errors/batch_execute_statement_error.py` |

### client.batch.batch_get_item

- **Route**: `POST /#BatchGetItem`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_item(x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetItemErrorBody]`
- **Error**: `BatchGetItemErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetItemOrStr` | `amazon_dynamodb/models/enums/x_amz_target_batch_get_item.py` |
| `BatchGetItemErrorBody` | `amazon_dynamodb/errors/batch_get_item_error.py` |

### client.batch.batch_write_item

- **Route**: `POST /#BatchWriteItem`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_write_item(x_amz_target: XAmzTargetBatchWriteItemOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchWriteItemErrorBody]`
- **Error**: `BatchWriteItemErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchWriteItemOrStr` | `amazon_dynamodb/models/enums/x_amz_target_batch_write_item.py` |
| `BatchWriteItemErrorBody` | `amazon_dynamodb/errors/batch_write_item_error.py` |


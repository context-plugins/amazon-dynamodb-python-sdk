<!-- Generated file — do not edit; regenerated with the SDK. -->

# Transactions — operations

Accessor: `client.transactions` · Source: `amazon_dynamodb/apis/transactions.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transactions.execute_transaction2

- **Route**: `POST /#ExecuteTransaction`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def execute_transaction2(x_amz_target: XAmzTargetExecuteTransactionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExecuteTransaction2ErrorBody]`
- **Error**: `ExecuteTransaction2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExecuteTransactionOrStr` | `amazon_dynamodb/models/enums/x_amz_target_execute_transaction.py` |
| `ExecuteTransaction2ErrorBody` | `amazon_dynamodb/errors/execute_transaction2_error.py` |

### client.transactions.transact_get_items2

- **Route**: `POST /#TransactGetItems`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def transact_get_items2(x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TransactGetItems2ErrorBody]`
- **Error**: `TransactGetItems2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTransactGetItemsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_transact_get_items.py` |
| `TransactGetItems2ErrorBody` | `amazon_dynamodb/errors/transact_get_items2_error.py` |

### client.transactions.transact_write_items2

- **Route**: `POST /#TransactWriteItems`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def transact_write_items2(x_amz_target: XAmzTargetTransactWriteItemsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TransactWriteItems2ErrorBody]`
- **Error**: `TransactWriteItems2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTransactWriteItemsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_transact_write_items.py` |
| `TransactWriteItems2ErrorBody` | `amazon_dynamodb/errors/transact_write_items2_error.py` |


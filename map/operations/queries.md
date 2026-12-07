<!-- Generated file — do not edit; regenerated with the SDK. -->

# Queries — operations

Accessor: `client.queries` · Source: `amazon_dynamodb/apis/queries.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.queries.execute_statement

- **Route**: `POST /#ExecuteStatement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def execute_statement(x_amz_target: XAmzTargetAmazonDynamoDbQueriesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExecuteStatementErrorBody]`
- **Error**: `ExecuteStatementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbQueriesApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_queries_api.py` |
| `ExecuteStatementErrorBody` | `amazon_dynamodb/errors/execute_statement_error.py` |

### client.queries.execute_transaction

- **Route**: `POST /#ExecuteTransaction`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def execute_transaction(x_amz_target: XAmzTargetExecuteTransactionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExecuteTransactionErrorBody]`
- **Error**: `ExecuteTransactionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExecuteTransactionOrStr` | `amazon_dynamodb/models/enums/x_amz_target_execute_transaction.py` |
| `ExecuteTransactionErrorBody` | `amazon_dynamodb/errors/execute_transaction_error.py` |

### client.queries.query2

- **Route**: `POST /#Query`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def query2(x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Query2ErrorBody]`
- **Error**: `Query2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetQueryOrStr` | `amazon_dynamodb/models/enums/x_amz_target_query.py` |
| `Query2ErrorBody` | `amazon_dynamodb/errors/query2_error.py` |

### client.queries.scan2

- **Route**: `POST /#Scan`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def scan2(x_amz_target: XAmzTargetScanOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Scan2ErrorBody]`
- **Error**: `Scan2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetScanOrStr` | `amazon_dynamodb/models/enums/x_amz_target_scan.py` |
| `Scan2ErrorBody` | `amazon_dynamodb/errors/scan2_error.py` |


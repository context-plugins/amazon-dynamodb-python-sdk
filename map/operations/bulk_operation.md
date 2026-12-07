<!-- Generated file — do not edit; regenerated with the SDK. -->

# BulkOperation — operations

Accessor: `client.bulk_operation` · Source: `amazon_dynamodb/apis/bulk_operation.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.bulk_operation.cancel_bulk_operation

- **Route**: `POST /#CancelBulkOperation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_bulk_operation(x_amz_target: XAmzTargetAmazonDynamoDbBulkOperationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelBulkOperationErrorBody]`
- **Error**: `CancelBulkOperationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbBulkOperationApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_bulk_operation_api.py` |
| `CancelBulkOperationErrorBody` | `amazon_dynamodb/errors/cancel_bulk_operation_error.py` |

### client.bulk_operation.decrease_replication_factor

- **Route**: `POST /#DecreaseReplicationFactor`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def decrease_replication_factor(x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DecreaseReplicationFactorErrorBody]`
- **Error**: `DecreaseReplicationFactorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDecreaseReplicationFactorOrStr` | `amazon_dynamodb/models/enums/x_amz_target_decrease_replication_factor.py` |
| `DecreaseReplicationFactorErrorBody` | `amazon_dynamodb/errors/decrease_replication_factor_error.py` |

### client.bulk_operation.describe_bulk_operation

- **Route**: `POST /#DescribeBulkOperation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_bulk_operation(x_amz_target: XAmzTargetDescribeBulkOperationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBulkOperationErrorBody]`
- **Error**: `DescribeBulkOperationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBulkOperationOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_bulk_operation.py` |
| `DescribeBulkOperationErrorBody` | `amazon_dynamodb/errors/describe_bulk_operation_error.py` |

### client.bulk_operation.increase_replication_factor

- **Route**: `POST /#IncreaseReplicationFactor`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def increase_replication_factor(x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IncreaseReplicationFactorErrorBody]`
- **Error**: `IncreaseReplicationFactorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetIncreaseReplicationFactorOrStr` | `amazon_dynamodb/models/enums/x_amz_target_increase_replication_factor.py` |
| `IncreaseReplicationFactorErrorBody` | `amazon_dynamodb/errors/increase_replication_factor_error.py` |

### client.bulk_operation.list_bulk_operations

- **Route**: `POST /#ListBulkOperations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_bulk_operations(x_amz_target: XAmzTargetListBulkOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBulkOperationsErrorBody]`
- **Error**: `ListBulkOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [421, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBulkOperationsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_list_bulk_operations.py` |
| `ListBulkOperationsErrorBody` | `amazon_dynamodb/errors/list_bulk_operations_error.py` |

### client.bulk_operation.query

- **Route**: `POST /#Query`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def query(x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, QueryErrorBody]`
- **Error**: `QueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetQueryOrStr` | `amazon_dynamodb/models/enums/x_amz_target_query.py` |
| `QueryErrorBody` | `amazon_dynamodb/errors/query_error.py` |

### client.bulk_operation.reboot_node

- **Route**: `POST /#RebootNode`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def reboot_node(x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootNodeErrorBody]`
- **Error**: `RebootNodeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRebootNodeOrStr` | `amazon_dynamodb/models/enums/x_amz_target_reboot_node.py` |
| `RebootNodeErrorBody` | `amazon_dynamodb/errors/reboot_node_error.py` |

### client.bulk_operation.scan

- **Route**: `POST /#Scan`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def scan(x_amz_target: XAmzTargetScanOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ScanErrorBody]`
- **Error**: `ScanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetScanOrStr` | `amazon_dynamodb/models/enums/x_amz_target_scan.py` |
| `ScanErrorBody` | `amazon_dynamodb/errors/scan_error.py` |

### client.bulk_operation.transact_get_items

- **Route**: `POST /#TransactGetItems`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def transact_get_items(x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TransactGetItemsErrorBody]`
- **Error**: `TransactGetItemsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTransactGetItemsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_transact_get_items.py` |
| `TransactGetItemsErrorBody` | `amazon_dynamodb/errors/transact_get_items_error.py` |

### client.bulk_operation.transact_write_items

- **Route**: `POST /#TransactWriteItems`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def transact_write_items(x_amz_target: XAmzTargetTransactWriteItemsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TransactWriteItemsErrorBody]`
- **Error**: `TransactWriteItemsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTransactWriteItemsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_transact_write_items.py` |
| `TransactWriteItemsErrorBody` | `amazon_dynamodb/errors/transact_write_items_error.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tables — operations

Accessor: `client.tables` · Source: `amazon_dynamodb/apis/tables.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tables.create_table

- **Route**: `POST /#CreateTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_table(x_amz_target: XAmzTargetAmazonDynamoDbTablesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTableErrorBody]`
- **Error**: `CreateTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbTablesApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_tables_api.py` |
| `CreateTableErrorBody` | `amazon_dynamodb/errors/create_table_error.py` |

### client.tables.delete_table

- **Route**: `POST /#DeleteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_table(x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTableErrorBody]`
- **Error**: `DeleteTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTableOrStr` | `amazon_dynamodb/models/enums/x_amz_target_delete_table.py` |
| `DeleteTableErrorBody` | `amazon_dynamodb/errors/delete_table_error.py` |

### client.tables.describe_endpoints

- **Route**: `POST /#DescribeEndpoints`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_endpoints(x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEndpointsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_endpoints.py` |

### client.tables.describe_limits

- **Route**: `POST /#DescribeLimits`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_limits(x_amz_target: XAmzTargetDescribeLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLimitsErrorBody]`
- **Error**: `DescribeLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLimitsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_limits.py` |
| `DescribeLimitsErrorBody` | `amazon_dynamodb/errors/describe_limits_error.py` |

### client.tables.describe_table

- **Route**: `POST /#DescribeTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_table(x_amz_target: XAmzTargetDescribeTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTableErrorBody]`
- **Error**: `DescribeTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTableOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_table.py` |
| `DescribeTableErrorBody` | `amazon_dynamodb/errors/describe_table_error.py` |

### client.tables.describe_table_replica_auto_scaling

- **Route**: `POST /#DescribeTableReplicaAutoScaling`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_table_replica_auto_scaling(x_amz_target: XAmzTargetDescribeTableReplicaAutoScalingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTableReplicaAutoScalingErrorBody]`
- **Error**: `DescribeTableReplicaAutoScalingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTableReplicaAutoScalingOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_table_replica_auto_scaling.py` |
| `DescribeTableReplicaAutoScalingErrorBody` | `amazon_dynamodb/errors/describe_table_replica_auto_scaling_error.py` |

### client.tables.export_table_to_point_in_time2

- **Route**: `POST /#ExportTableToPointInTime`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def export_table_to_point_in_time2(x_amz_target: XAmzTargetExportTableToPointInTimeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportTableToPointInTime2ErrorBody]`
- **Error**: `ExportTableToPointInTime2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportTableToPointInTimeOrStr` | `amazon_dynamodb/models/enums/x_amz_target_export_table_to_point_in_time.py` |
| `ExportTableToPointInTime2ErrorBody` | `amazon_dynamodb/errors/export_table_to_point_in_time2_error.py` |

### client.tables.import_table2

- **Route**: `POST /#ImportTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_table2(x_amz_target: XAmzTargetImportTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportTable2ErrorBody]`
- **Error**: `ImportTable2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetImportTableOrStr` | `amazon_dynamodb/models/enums/x_amz_target_import_table.py` |
| `ImportTable2ErrorBody` | `amazon_dynamodb/errors/import_table2_error.py` |

### client.tables.list_tables

- **Route**: `POST /#ListTables`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tables(x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTablesErrorBody]`
- **Error**: `ListTablesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTablesOrStr` | `amazon_dynamodb/models/enums/x_amz_target_list_tables.py` |
| `ListTablesErrorBody` | `amazon_dynamodb/errors/list_tables_error.py` |

### client.tables.restore_table_from_backup2

- **Route**: `POST /#RestoreTableFromBackup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_table_from_backup2(x_amz_target: XAmzTargetRestoreTableFromBackupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreTableFromBackup2ErrorBody]`
- **Error**: `RestoreTableFromBackup2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRestoreTableFromBackupOrStr` | `amazon_dynamodb/models/enums/x_amz_target_restore_table_from_backup.py` |
| `RestoreTableFromBackup2ErrorBody` | `amazon_dynamodb/errors/restore_table_from_backup2_error.py` |

### client.tables.restore_table_to_point_in_time2

- **Route**: `POST /#RestoreTableToPointInTime`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_table_to_point_in_time2(x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreTableToPointInTime2ErrorBody]`
- **Error**: `RestoreTableToPointInTime2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRestoreTableToPointInTimeOrStr` | `amazon_dynamodb/models/enums/x_amz_target_restore_table_to_point_in_time.py` |
| `RestoreTableToPointInTime2ErrorBody` | `amazon_dynamodb/errors/restore_table_to_point_in_time2_error.py` |

### client.tables.update_table

- **Route**: `POST /#UpdateTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_table(x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTableErrorBody]`
- **Error**: `UpdateTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTableOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_table.py` |
| `UpdateTableErrorBody` | `amazon_dynamodb/errors/update_table_error.py` |

### client.tables.update_table_replica_auto_scaling

- **Route**: `POST /#UpdateTableReplicaAutoScaling`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_table_replica_auto_scaling(x_amz_target: XAmzTargetUpdateTableReplicaAutoScalingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTableReplicaAutoScalingErrorBody]`
- **Error**: `UpdateTableReplicaAutoScalingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTableReplicaAutoScalingOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_table_replica_auto_scaling.py` |
| `UpdateTableReplicaAutoScalingErrorBody` | `amazon_dynamodb/errors/update_table_replica_auto_scaling_error.py` |


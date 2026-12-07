<!-- Generated file — do not edit; regenerated with the SDK. -->

# Backups — operations

Accessor: `client.backups` · Source: `amazon_dynamodb/apis/backups.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.backups.create_backup

- **Route**: `POST /#CreateBackup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_backup(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBackupErrorBody]`
- **Error**: `CreateBackupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_dynamodb/models/enums/x_amz_target.py` |
| `CreateBackupErrorBody` | `amazon_dynamodb/errors/create_backup_error.py` |

### client.backups.delete_backup

- **Route**: `POST /#DeleteBackup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_backup(x_amz_target: XAmzTargetDeleteBackupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBackupErrorBody]`
- **Error**: `DeleteBackupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBackupOrStr` | `amazon_dynamodb/models/enums/x_amz_target_delete_backup.py` |
| `DeleteBackupErrorBody` | `amazon_dynamodb/errors/delete_backup_error.py` |

### client.backups.describe_backup

- **Route**: `POST /#DescribeBackup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_backup(x_amz_target: XAmzTargetDescribeBackupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBackupErrorBody]`
- **Error**: `DescribeBackupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBackupOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_backup.py` |
| `DescribeBackupErrorBody` | `amazon_dynamodb/errors/describe_backup_error.py` |

### client.backups.describe_continuous_backups

- **Route**: `POST /#DescribeContinuousBackups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_continuous_backups(x_amz_target: XAmzTargetDescribeContinuousBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeContinuousBackupsErrorBody]`
- **Error**: `DescribeContinuousBackupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeContinuousBackupsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_continuous_backups.py` |
| `DescribeContinuousBackupsErrorBody` | `amazon_dynamodb/errors/describe_continuous_backups_error.py` |

### client.backups.list_backups

- **Route**: `POST /#ListBackups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_backups(x_amz_target: XAmzTargetListBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBackupsErrorBody]`
- **Error**: `ListBackupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBackupsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_list_backups.py` |
| `ListBackupsErrorBody` | `amazon_dynamodb/errors/list_backups_error.py` |

### client.backups.restore_table_from_backup

- **Route**: `POST /#RestoreTableFromBackup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_table_from_backup(x_amz_target: XAmzTargetRestoreTableFromBackupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreTableFromBackupErrorBody]`
- **Error**: `RestoreTableFromBackupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRestoreTableFromBackupOrStr` | `amazon_dynamodb/models/enums/x_amz_target_restore_table_from_backup.py` |
| `RestoreTableFromBackupErrorBody` | `amazon_dynamodb/errors/restore_table_from_backup_error.py` |

### client.backups.restore_table_to_point_in_time

- **Route**: `POST /#RestoreTableToPointInTime`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_table_to_point_in_time(x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreTableToPointInTimeErrorBody]`
- **Error**: `RestoreTableToPointInTimeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRestoreTableToPointInTimeOrStr` | `amazon_dynamodb/models/enums/x_amz_target_restore_table_to_point_in_time.py` |
| `RestoreTableToPointInTimeErrorBody` | `amazon_dynamodb/errors/restore_table_to_point_in_time_error.py` |

### client.backups.update_continuous_backups

- **Route**: `POST /#UpdateContinuousBackups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_continuous_backups(x_amz_target: XAmzTargetUpdateContinuousBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContinuousBackupsErrorBody]`
- **Error**: `UpdateContinuousBackupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContinuousBackupsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_continuous_backups.py` |
| `UpdateContinuousBackupsErrorBody` | `amazon_dynamodb/errors/update_continuous_backups_error.py` |


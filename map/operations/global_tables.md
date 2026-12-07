<!-- Generated file — do not edit; regenerated with the SDK. -->

# GlobalTables — operations

Accessor: `client.global_tables` · Source: `amazon_dynamodb/apis/global_tables.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.global_tables.create_global_table

- **Route**: `POST /#CreateGlobalTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_global_table(x_amz_target: XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGlobalTableErrorBody]`
- **Error**: `CreateGlobalTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_global_tables_api.py` |
| `CreateGlobalTableErrorBody` | `amazon_dynamodb/errors/create_global_table_error.py` |

### client.global_tables.describe_global_table

- **Route**: `POST /#DescribeGlobalTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_global_table(x_amz_target: XAmzTargetDescribeGlobalTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGlobalTableErrorBody]`
- **Error**: `DescribeGlobalTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGlobalTableOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_global_table.py` |
| `DescribeGlobalTableErrorBody` | `amazon_dynamodb/errors/describe_global_table_error.py` |

### client.global_tables.describe_global_table_settings

- **Route**: `POST /#DescribeGlobalTableSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_global_table_settings(x_amz_target: XAmzTargetDescribeGlobalTableSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGlobalTableSettingsErrorBody]`
- **Error**: `DescribeGlobalTableSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGlobalTableSettingsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_global_table_settings.py` |
| `DescribeGlobalTableSettingsErrorBody` | `amazon_dynamodb/errors/describe_global_table_settings_error.py` |

### client.global_tables.list_global_tables

- **Route**: `POST /#ListGlobalTables`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_global_tables(x_amz_target: XAmzTargetListGlobalTablesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGlobalTablesErrorBody]`
- **Error**: `ListGlobalTablesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGlobalTablesOrStr` | `amazon_dynamodb/models/enums/x_amz_target_list_global_tables.py` |
| `ListGlobalTablesErrorBody` | `amazon_dynamodb/errors/list_global_tables_error.py` |

### client.global_tables.update_global_table

- **Route**: `POST /#UpdateGlobalTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_global_table(x_amz_target: XAmzTargetUpdateGlobalTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGlobalTableErrorBody]`
- **Error**: `UpdateGlobalTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateGlobalTableOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_global_table.py` |
| `UpdateGlobalTableErrorBody` | `amazon_dynamodb/errors/update_global_table_error.py` |

### client.global_tables.update_global_table_settings

- **Route**: `POST /#UpdateGlobalTableSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_global_table_settings(x_amz_target: XAmzTargetUpdateGlobalTableSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGlobalTableSettingsErrorBody]`
- **Error**: `UpdateGlobalTableSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateGlobalTableSettingsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_global_table_settings.py` |
| `UpdateGlobalTableSettingsErrorBody` | `amazon_dynamodb/errors/update_global_table_settings_error.py` |


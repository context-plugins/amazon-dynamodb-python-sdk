<!-- Generated file — do not edit; regenerated with the SDK. -->

# ExportsImports — operations

Accessor: `client.exports_imports` · Source: `amazon_dynamodb/apis/exports_imports.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.exports_imports.describe_export

- **Route**: `POST /#DescribeExport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_export(x_amz_target: XAmzTargetDescribeExportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeExportErrorBody]`
- **Error**: `DescribeExportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeExportOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_export.py` |
| `DescribeExportErrorBody` | `amazon_dynamodb/errors/describe_export_error.py` |

### client.exports_imports.describe_import

- **Route**: `POST /#DescribeImport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_import(x_amz_target: XAmzTargetDescribeImportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeImportErrorBody]`
- **Error**: `DescribeImportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeImportOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_import.py` |
| `DescribeImportErrorBody` | `amazon_dynamodb/errors/describe_import_error.py` |

### client.exports_imports.export_table_to_point_in_time

- **Route**: `POST /#ExportTableToPointInTime`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def export_table_to_point_in_time(x_amz_target: XAmzTargetAmazonDynamoDbExportsImportsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportTableToPointInTimeErrorBody]`
- **Error**: `ExportTableToPointInTimeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbExportsImportsApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_exports_imports_api.py` |
| `ExportTableToPointInTimeErrorBody` | `amazon_dynamodb/errors/export_table_to_point_in_time_error.py` |

### client.exports_imports.import_table

- **Route**: `POST /#ImportTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_table(x_amz_target: XAmzTargetImportTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportTableErrorBody]`
- **Error**: `ImportTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetImportTableOrStr` | `amazon_dynamodb/models/enums/x_amz_target_import_table.py` |
| `ImportTableErrorBody` | `amazon_dynamodb/errors/import_table_error.py` |

### client.exports_imports.list_exports

- **Route**: `POST /#ListExports`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_exports(x_amz_target: XAmzTargetListExportsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListExportsErrorBody]`
- **Error**: `ListExportsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListExportsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_list_exports.py` |
| `ListExportsErrorBody` | `amazon_dynamodb/errors/list_exports_error.py` |

### client.exports_imports.list_imports

- **Route**: `POST /#ListImports`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_imports(x_amz_target: XAmzTargetListImportsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListImportsErrorBody]`
- **Error**: `ListImportsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListImportsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_list_imports.py` |
| `ListImportsErrorBody` | `amazon_dynamodb/errors/list_imports_error.py` |


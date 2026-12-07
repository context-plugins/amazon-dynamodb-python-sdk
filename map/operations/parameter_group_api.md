<!-- Generated file — do not edit; regenerated with the SDK. -->

# ParameterGroupApi — operations

Accessor: `client.parameter_group_api` · Source: `amazon_dynamodb/apis/parameter_group_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.parameter_group_api.create_parameter_group

- **Route**: `POST /#CreateParameterGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_parameter_group(x_amz_target: XAmzTargetAmazonDynamoDbParameterGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateParameterGroupErrorBody]`
- **Error**: `CreateParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbParameterGroupApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_parameter_group_api.py` |
| `CreateParameterGroupErrorBody` | `amazon_dynamodb/errors/create_parameter_group_error.py` |

### client.parameter_group_api.delete_parameter_group

- **Route**: `POST /#DeleteParameterGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_parameter_group(x_amz_target: XAmzTargetDeleteParameterGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteParameterGroupErrorBody]`
- **Error**: `DeleteParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteParameterGroupOrStr` | `amazon_dynamodb/models/enums/x_amz_target_delete_parameter_group.py` |
| `DeleteParameterGroupErrorBody` | `amazon_dynamodb/errors/delete_parameter_group_error.py` |

### client.parameter_group_api.describe_parameter_groups

- **Route**: `POST /#DescribeParameterGroups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_parameter_groups(x_amz_target: XAmzTargetDescribeParameterGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeParameterGroupsErrorBody]`
- **Error**: `DescribeParameterGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeParameterGroupsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_parameter_groups.py` |
| `DescribeParameterGroupsErrorBody` | `amazon_dynamodb/errors/describe_parameter_groups_error.py` |

### client.parameter_group_api.update_parameter_group

- **Route**: `POST /#UpdateParameterGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_parameter_group(x_amz_target: XAmzTargetUpdateParameterGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateParameterGroupErrorBody]`
- **Error**: `UpdateParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateParameterGroupOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_parameter_group.py` |
| `UpdateParameterGroupErrorBody` | `amazon_dynamodb/errors/update_parameter_group_error.py` |


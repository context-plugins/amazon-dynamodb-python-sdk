<!-- Generated file — do not edit; regenerated with the SDK. -->

# SubnetGroupApi — operations

Accessor: `client.subnet_group_api` · Source: `amazon_dynamodb/apis/subnet_group_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subnet_group_api.create_subnet_group

- **Route**: `POST /#CreateSubnetGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_subnet_group(x_amz_target: XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSubnetGroupErrorBody]`
- **Error**: `CreateSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_subnet_group_api.py` |
| `CreateSubnetGroupErrorBody` | `amazon_dynamodb/errors/create_subnet_group_error.py` |

### client.subnet_group_api.delete_subnet_group

- **Route**: `POST /#DeleteSubnetGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_subnet_group(x_amz_target: XAmzTargetDeleteSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSubnetGroupErrorBody]`
- **Error**: `DeleteSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteSubnetGroupOrStr` | `amazon_dynamodb/models/enums/x_amz_target_delete_subnet_group.py` |
| `DeleteSubnetGroupErrorBody` | `amazon_dynamodb/errors/delete_subnet_group_error.py` |

### client.subnet_group_api.describe_subnet_groups

- **Route**: `POST /#DescribeSubnetGroups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_subnet_groups(x_amz_target: XAmzTargetDescribeSubnetGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSubnetGroupsErrorBody]`
- **Error**: `DescribeSubnetGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSubnetGroupsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_subnet_groups.py` |
| `DescribeSubnetGroupsErrorBody` | `amazon_dynamodb/errors/describe_subnet_groups_error.py` |

### client.subnet_group_api.update_subnet_group

- **Route**: `POST /#UpdateSubnetGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_subnet_group(x_amz_target: XAmzTargetUpdateSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSubnetGroupErrorBody]`
- **Error**: `UpdateSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateSubnetGroupOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_subnet_group.py` |
| `UpdateSubnetGroupErrorBody` | `amazon_dynamodb/errors/update_subnet_group_error.py` |


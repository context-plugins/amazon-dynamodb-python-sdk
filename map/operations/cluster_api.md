<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClusterApi — operations

Accessor: `client.cluster_api` · Source: `amazon_dynamodb/apis/cluster_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cluster_api.create_cluster

- **Route**: `POST /#CreateCluster`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_cluster(x_amz_target: XAmzTargetAmazonDynamoDbClusterApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateClusterErrorBody]`
- **Error**: `CreateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbClusterApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_cluster_api.py` |
| `CreateClusterErrorBody` | `amazon_dynamodb/errors/create_cluster_error.py` |

### client.cluster_api.delete_cluster

- **Route**: `POST /#DeleteCluster`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_cluster(x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteClusterErrorBody]`
- **Error**: `DeleteClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteClusterOrStr` | `amazon_dynamodb/models/enums/x_amz_target_delete_cluster.py` |
| `DeleteClusterErrorBody` | `amazon_dynamodb/errors/delete_cluster_error.py` |

### client.cluster_api.describe_clusters

- **Route**: `POST /#DescribeClusters`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_clusters(x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeClustersErrorBody]`
- **Error**: `DescribeClustersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeClustersOrStr` | `amazon_dynamodb/models/enums/x_amz_target_describe_clusters.py` |
| `DescribeClustersErrorBody` | `amazon_dynamodb/errors/describe_clusters_error.py` |

### client.cluster_api.update_cluster

- **Route**: `POST /#UpdateCluster`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_cluster(x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateClusterErrorBody]`
- **Error**: `UpdateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateClusterOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_cluster.py` |
| `UpdateClusterErrorBody` | `amazon_dynamodb/errors/update_cluster_error.py` |


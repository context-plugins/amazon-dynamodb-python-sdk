<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_dynamodb/apis/tags.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.list_tags

- **Route**: `POST /#ListTags`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_tags(x_amz_target: XAmzTargetAmazonDynamoDbTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsErrorBody]`
- **Error**: `ListTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbTagsApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_tags_api.py` |
| `ListTagsErrorBody` | `amazon_dynamodb/errors/list_tags_error.py` |

### client.tags.list_tags_of_resource

- **Route**: `POST /#ListTagsOfResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_of_resource(x_amz_target: XAmzTargetListTagsOfResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsOfResourceErrorBody]`
- **Error**: `ListTagsOfResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsOfResourceOrStr` | `amazon_dynamodb/models/enums/x_amz_target_list_tags_of_resource.py` |
| `ListTagsOfResourceErrorBody` | `amazon_dynamodb/errors/list_tags_of_resource_error.py` |

### client.tags.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 421, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_dynamodb/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_dynamodb/errors/tag_resource_error.py` |


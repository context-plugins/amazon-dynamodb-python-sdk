<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContributorInsights — operations

Accessor: `client.contributor_insights` · Source: `amazon_dynamodb/apis/contributor_insights.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contributor_insights.describe_contributor_insights

- **Route**: `POST /#DescribeContributorInsights`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_contributor_insights(x_amz_target: XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeContributorInsightsErrorBody]`
- **Error**: `DescribeContributorInsightsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr` | `amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_contributor_insights_api.py` |
| `DescribeContributorInsightsErrorBody` | `amazon_dynamodb/errors/describe_contributor_insights_error.py` |

### client.contributor_insights.list_contributor_insights

- **Route**: `POST /#ListContributorInsights`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contributor_insights(x_amz_target: XAmzTargetListContributorInsightsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContributorInsightsErrorBody]`
- **Error**: `ListContributorInsightsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContributorInsightsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_list_contributor_insights.py` |
| `ListContributorInsightsErrorBody` | `amazon_dynamodb/errors/list_contributor_insights_error.py` |

### client.contributor_insights.update_contributor_insights

- **Route**: `POST /#UpdateContributorInsights`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contributor_insights(x_amz_target: XAmzTargetUpdateContributorInsightsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContributorInsightsErrorBody]`
- **Error**: `UpdateContributorInsightsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContributorInsightsOrStr` | `amazon_dynamodb/models/enums/x_amz_target_update_contributor_insights.py` |
| `UpdateContributorInsightsErrorBody` | `amazon_dynamodb/errors/update_contributor_insights_error.py` |


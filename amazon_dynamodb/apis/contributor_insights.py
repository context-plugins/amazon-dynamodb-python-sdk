from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.describe_contributor_insights_error import (
    DescribeContributorInsightsErrorBody,
    describe_contributor_insights_error_mapper,
)
from ..errors.list_contributor_insights_error import (
    ListContributorInsightsErrorBody,
    list_contributor_insights_error_mapper,
)
from ..errors.update_contributor_insights_error import (
    UpdateContributorInsightsErrorBody,
    update_contributor_insights_error_mapper,
)
from ..models.enums.x_amz_target_amazon_dynamo_db_contributor_insights_api import (
    XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr,
)
from ..models.enums.x_amz_target_list_contributor_insights import XAmzTargetListContributorInsightsOrStr
from ..models.enums.x_amz_target_update_contributor_insights import XAmzTargetUpdateContributorInsightsOrStr
from ..server.server import Server


class ContributorInsights:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContributorInsightsWithRawResponse(client, server, auth)

    def describe_contributor_insights(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about contributor insights for a given table or global secondary index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_contributor_insights(x_amz_target, request_options=request_options)
        )

    def list_contributor_insights(
        self,
        x_amz_target: XAmzTargetListContributorInsightsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of ContributorInsightsSummary for a table and all its global secondary indexes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_contributor_insights(x_amz_target, request_options=request_options))

    def update_contributor_insights(
        self,
        x_amz_target: XAmzTargetUpdateContributorInsightsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the status for contributor insights for a specific table or index. CloudWatch Contributor Insights
        for DynamoDB graphs display the partition key and (if applicable) sort key of frequently accessed items and
        frequently throttled items in plaintext. If you require the use of Amazon Web Services Key Management Service
        (KMS) to encrypt this table’s partition key and sort key data with an Amazon Web Services managed key or
        customer managed key, you should not enable CloudWatch Contributor Insights for DynamoDB for this table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_contributor_insights(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ContributorInsightsWithRawResponse:
        return self._with_raw_response


class AsyncContributorInsights:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContributorInsightsWithRawResponse(client, server, auth)

    async def describe_contributor_insights(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about contributor insights for a given table or global secondary index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_contributor_insights(x_amz_target, request_options=request_options)
        )

    async def list_contributor_insights(
        self,
        x_amz_target: XAmzTargetListContributorInsightsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of ContributorInsightsSummary for a table and all its global secondary indexes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_contributor_insights(x_amz_target, request_options=request_options)
        )

    async def update_contributor_insights(
        self,
        x_amz_target: XAmzTargetUpdateContributorInsightsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the status for contributor insights for a specific table or index. CloudWatch Contributor Insights
        for DynamoDB graphs display the partition key and (if applicable) sort key of frequently accessed items and
        frequently throttled items in plaintext. If you require the use of Amazon Web Services Key Management Service
        (KMS) to encrypt this table’s partition key and sort key data with an Amazon Web Services managed key or
        customer managed key, you should not enable CloudWatch Contributor Insights for DynamoDB for this table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_contributor_insights(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncContributorInsightsWithRawResponse:
        return self._with_raw_response


class ContributorInsightsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_contributor_insights(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContributorInsightsErrorBody]:
        """Returns information about contributor insights for a given table or global secondary index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContributorInsights"),
            headers=[
                param[XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_contributor_insights_error_mapper,
            request_options=request_options,
        )

    def list_contributor_insights(
        self,
        x_amz_target: XAmzTargetListContributorInsightsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContributorInsightsErrorBody]:
        """Returns a list of ContributorInsightsSummary for a table and all its global secondary indexes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContributorInsights"),
            headers=[
                param[XAmzTargetListContributorInsightsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_contributor_insights_error_mapper,
            request_options=request_options,
        )

    def update_contributor_insights(
        self,
        x_amz_target: XAmzTargetUpdateContributorInsightsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContributorInsightsErrorBody]:
        """Updates the status for contributor insights for a specific table or index. CloudWatch Contributor Insights
        for DynamoDB graphs display the partition key and (if applicable) sort key of frequently accessed items and
        frequently throttled items in plaintext. If you require the use of Amazon Web Services Key Management Service
        (KMS) to encrypt this table’s partition key and sort key data with an Amazon Web Services managed key or
        customer managed key, you should not enable CloudWatch Contributor Insights for DynamoDB for this table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContributorInsights"),
            headers=[
                param[XAmzTargetUpdateContributorInsightsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_contributor_insights_error_mapper,
            request_options=request_options,
        )


class AsyncContributorInsightsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_contributor_insights(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContributorInsightsErrorBody]:
        """Returns information about contributor insights for a given table or global secondary index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContributorInsights"),
            headers=[
                param[XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_contributor_insights_error_mapper,
            request_options=request_options,
        )

    async def list_contributor_insights(
        self,
        x_amz_target: XAmzTargetListContributorInsightsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContributorInsightsErrorBody]:
        """Returns a list of ContributorInsightsSummary for a table and all its global secondary indexes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContributorInsights"),
            headers=[
                param[XAmzTargetListContributorInsightsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_contributor_insights_error_mapper,
            request_options=request_options,
        )

    async def update_contributor_insights(
        self,
        x_amz_target: XAmzTargetUpdateContributorInsightsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContributorInsightsErrorBody]:
        """Updates the status for contributor insights for a specific table or index. CloudWatch Contributor Insights
        for DynamoDB graphs display the partition key and (if applicable) sort key of frequently accessed items and
        frequently throttled items in plaintext. If you require the use of Amazon Web Services Key Management Service
        (KMS) to encrypt this table’s partition key and sort key data with an Amazon Web Services managed key or
        customer managed key, you should not enable CloudWatch Contributor Insights for DynamoDB for this table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContributorInsights"),
            headers=[
                param[XAmzTargetUpdateContributorInsightsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_contributor_insights_error_mapper,
            request_options=request_options,
        )

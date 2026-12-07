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
from ..errors.describe_time_to_live_error import DescribeTimeToLiveErrorBody, describe_time_to_live_error_mapper
from ..errors.update_time_to_live_error import UpdateTimeToLiveErrorBody, update_time_to_live_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_ttl_api import XAmzTargetAmazonDynamoDbTtlApiOrStr
from ..models.enums.x_amz_target_update_time_to_live import XAmzTargetUpdateTimeToLiveOrStr
from ..server.server import Server


class Ttl:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TtlWithRawResponse(client, server, auth)

    def describe_time_to_live(
        self, x_amz_target: XAmzTargetAmazonDynamoDbTtlApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gives a description of the Time to Live (TTL) status on the specified table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_time_to_live(x_amz_target, request_options=request_options))

    def update_time_to_live(
        self, x_amz_target: XAmzTargetUpdateTimeToLiveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The UpdateTimeToLive method enables or disables Time to Live (TTL) for the specified table. A successful
        UpdateTimeToLive call returns the current TimeToLiveSpecification. It can take up to one hour for the change to
        fully process. Any additional UpdateTimeToLive calls for the same table during this one hour duration result in
        a ValidationException. TTL compares the current time in epoch time format to the time stored in the TTL
        attribute of an item. If the epoch time value stored in the attribute is less than the current time, the item is
        marked as expired and subsequently deleted. The epoch time format is the number of seconds elapsed since
        12:00:00 AM January 1, 1970 UTC. DynamoDB deletes expired items on a best-effort basis to ensure availability of
        throughput for other data operations. DynamoDB typically deletes expired items within two days of expiration.
        The exact duration within which an item gets deleted after expiration is specific to the nature of the workload.
        Items that have expired and not been deleted will still show up in reads, queries, and scans. As items are
        deleted, they are removed from any local secondary index and global secondary index immediately in the sam

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_time_to_live(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TtlWithRawResponse:
        return self._with_raw_response


class AsyncTtl:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTtlWithRawResponse(client, server, auth)

    async def describe_time_to_live(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbTtlApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gives a description of the Time to Live (TTL) status on the specified table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_time_to_live(x_amz_target, request_options=request_options)
        )

    async def update_time_to_live(
        self, x_amz_target: XAmzTargetUpdateTimeToLiveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The UpdateTimeToLive method enables or disables Time to Live (TTL) for the specified table. A successful
        UpdateTimeToLive call returns the current TimeToLiveSpecification. It can take up to one hour for the change to
        fully process. Any additional UpdateTimeToLive calls for the same table during this one hour duration result in
        a ValidationException. TTL compares the current time in epoch time format to the time stored in the TTL
        attribute of an item. If the epoch time value stored in the attribute is less than the current time, the item is
        marked as expired and subsequently deleted. The epoch time format is the number of seconds elapsed since
        12:00:00 AM January 1, 1970 UTC. DynamoDB deletes expired items on a best-effort basis to ensure availability of
        throughput for other data operations. DynamoDB typically deletes expired items within two days of expiration.
        The exact duration within which an item gets deleted after expiration is specific to the nature of the workload.
        Items that have expired and not been deleted will still show up in reads, queries, and scans. As items are
        deleted, they are removed from any local secondary index and global secondary index immediately in the sam

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_time_to_live(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTtlWithRawResponse:
        return self._with_raw_response


class TtlWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_time_to_live(
        self, x_amz_target: XAmzTargetAmazonDynamoDbTtlApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTimeToLiveErrorBody]:
        """Gives a description of the Time to Live (TTL) status on the specified table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTimeToLive"),
            headers=[
                param[XAmzTargetAmazonDynamoDbTtlApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_time_to_live_error_mapper,
            request_options=request_options,
        )

    def update_time_to_live(
        self, x_amz_target: XAmzTargetUpdateTimeToLiveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTimeToLiveErrorBody]:
        """The UpdateTimeToLive method enables or disables Time to Live (TTL) for the specified table. A successful
        UpdateTimeToLive call returns the current TimeToLiveSpecification. It can take up to one hour for the change to
        fully process. Any additional UpdateTimeToLive calls for the same table during this one hour duration result in
        a ValidationException. TTL compares the current time in epoch time format to the time stored in the TTL
        attribute of an item. If the epoch time value stored in the attribute is less than the current time, the item is
        marked as expired and subsequently deleted. The epoch time format is the number of seconds elapsed since
        12:00:00 AM January 1, 1970 UTC. DynamoDB deletes expired items on a best-effort basis to ensure availability of
        throughput for other data operations. DynamoDB typically deletes expired items within two days of expiration.
        The exact duration within which an item gets deleted after expiration is specific to the nature of the workload.
        Items that have expired and not been deleted will still show up in reads, queries, and scans. As items are
        deleted, they are removed from any local secondary index and global secondary index immediately in the sam

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTimeToLive"),
            headers=[
                param[XAmzTargetUpdateTimeToLiveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_time_to_live_error_mapper,
            request_options=request_options,
        )


class AsyncTtlWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_time_to_live(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbTtlApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTimeToLiveErrorBody]:
        """Gives a description of the Time to Live (TTL) status on the specified table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTimeToLive"),
            headers=[
                param[XAmzTargetAmazonDynamoDbTtlApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_time_to_live_error_mapper,
            request_options=request_options,
        )

    async def update_time_to_live(
        self, x_amz_target: XAmzTargetUpdateTimeToLiveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTimeToLiveErrorBody]:
        """The UpdateTimeToLive method enables or disables Time to Live (TTL) for the specified table. A successful
        UpdateTimeToLive call returns the current TimeToLiveSpecification. It can take up to one hour for the change to
        fully process. Any additional UpdateTimeToLive calls for the same table during this one hour duration result in
        a ValidationException. TTL compares the current time in epoch time format to the time stored in the TTL
        attribute of an item. If the epoch time value stored in the attribute is less than the current time, the item is
        marked as expired and subsequently deleted. The epoch time format is the number of seconds elapsed since
        12:00:00 AM January 1, 1970 UTC. DynamoDB deletes expired items on a best-effort basis to ensure availability of
        throughput for other data operations. DynamoDB typically deletes expired items within two days of expiration.
        The exact duration within which an item gets deleted after expiration is specific to the nature of the workload.
        Items that have expired and not been deleted will still show up in reads, queries, and scans. As items are
        deleted, they are removed from any local secondary index and global secondary index immediately in the sam

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTimeToLive"),
            headers=[
                param[XAmzTargetUpdateTimeToLiveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_time_to_live_error_mapper,
            request_options=request_options,
        )

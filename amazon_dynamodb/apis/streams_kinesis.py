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
from ..errors.describe_kinesis_streaming_destination_error import (
    DescribeKinesisStreamingDestinationErrorBody,
    describe_kinesis_streaming_destination_error_mapper,
)
from ..errors.disable_kinesis_streaming_destination_error import (
    DisableKinesisStreamingDestinationErrorBody,
    disable_kinesis_streaming_destination_error_mapper,
)
from ..errors.enable_kinesis_streaming_destination_error import (
    EnableKinesisStreamingDestinationErrorBody,
    enable_kinesis_streaming_destination_error_mapper,
)
from ..errors.update_kinesis_streaming_destination_error import (
    UpdateKinesisStreamingDestinationErrorBody,
    update_kinesis_streaming_destination_error_mapper,
)
from ..models.enums.x_amz_target_amazon_dynamo_db_streams_kinesis_api import (
    XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr,
)
from ..models.enums.x_amz_target_disable_kinesis_streaming_destination import (
    XAmzTargetDisableKinesisStreamingDestinationOrStr,
)
from ..models.enums.x_amz_target_enable_kinesis_streaming_destination import (
    XAmzTargetEnableKinesisStreamingDestinationOrStr,
)
from ..models.enums.x_amz_target_update_kinesis_streaming_destination import (
    XAmzTargetUpdateKinesisStreamingDestinationOrStr,
)
from ..server.server import Server


class StreamsKinesis:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StreamsKinesisWithRawResponse(client, server, auth)

    def describe_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the status of Kinesis streaming.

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
            self._with_raw_response.describe_kinesis_streaming_destination(
                x_amz_target, request_options=request_options
            ),
        )

    def disable_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetDisableKinesisStreamingDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stops replication from the DynamoDB table to the Kinesis data stream. This is done without deleting either of
        the resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_kinesis_streaming_destination(x_amz_target, request_options=request_options)
        )

    def enable_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetEnableKinesisStreamingDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts table data replication to the specified Kinesis data stream at a timestamp chosen during the enable
        workflow. If this operation doesn't return results immediately, use DescribeKinesisStreamingDestination to check
        if streaming to the Kinesis data stream is ACTIVE.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_kinesis_streaming_destination(x_amz_target, request_options=request_options)
        )

    def update_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetUpdateKinesisStreamingDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The command to update the Kinesis stream destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_kinesis_streaming_destination(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StreamsKinesisWithRawResponse:
        return self._with_raw_response


class AsyncStreamsKinesis:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStreamsKinesisWithRawResponse(client, server, auth)

    async def describe_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the status of Kinesis streaming.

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
            await self._with_raw_response.describe_kinesis_streaming_destination(
                x_amz_target, request_options=request_options
            ),
        )

    async def disable_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetDisableKinesisStreamingDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops replication from the DynamoDB table to the Kinesis data stream. This is done without deleting either of
        the resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_kinesis_streaming_destination(
                x_amz_target, request_options=request_options
            ),
        )

    async def enable_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetEnableKinesisStreamingDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts table data replication to the specified Kinesis data stream at a timestamp chosen during the enable
        workflow. If this operation doesn't return results immediately, use DescribeKinesisStreamingDestination to check
        if streaming to the Kinesis data stream is ACTIVE.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_kinesis_streaming_destination(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetUpdateKinesisStreamingDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The command to update the Kinesis stream destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_kinesis_streaming_destination(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStreamsKinesisWithRawResponse:
        return self._with_raw_response


class StreamsKinesisWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeKinesisStreamingDestinationErrorBody]:
        """Returns information about the status of Kinesis streaming.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeKinesisStreamingDestination"),
            headers=[
                param[XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_kinesis_streaming_destination_error_mapper,
            request_options=request_options,
        )

    def disable_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetDisableKinesisStreamingDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableKinesisStreamingDestinationErrorBody]:
        """Stops replication from the DynamoDB table to the Kinesis data stream. This is done without deleting either of
        the resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableKinesisStreamingDestination"),
            headers=[
                param[XAmzTargetDisableKinesisStreamingDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_kinesis_streaming_destination_error_mapper,
            request_options=request_options,
        )

    def enable_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetEnableKinesisStreamingDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableKinesisStreamingDestinationErrorBody]:
        """Starts table data replication to the specified Kinesis data stream at a timestamp chosen during the enable
        workflow. If this operation doesn't return results immediately, use DescribeKinesisStreamingDestination to check
        if streaming to the Kinesis data stream is ACTIVE.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableKinesisStreamingDestination"),
            headers=[
                param[XAmzTargetEnableKinesisStreamingDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_kinesis_streaming_destination_error_mapper,
            request_options=request_options,
        )

    def update_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetUpdateKinesisStreamingDestinationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateKinesisStreamingDestinationErrorBody]:
        """The command to update the Kinesis stream destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateKinesisStreamingDestination"),
            headers=[
                param[XAmzTargetUpdateKinesisStreamingDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_kinesis_streaming_destination_error_mapper,
            request_options=request_options,
        )


class AsyncStreamsKinesisWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeKinesisStreamingDestinationErrorBody]:
        """Returns information about the status of Kinesis streaming.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeKinesisStreamingDestination"),
            headers=[
                param[XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_kinesis_streaming_destination_error_mapper,
            request_options=request_options,
        )

    async def disable_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetDisableKinesisStreamingDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableKinesisStreamingDestinationErrorBody]:
        """Stops replication from the DynamoDB table to the Kinesis data stream. This is done without deleting either of
        the resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableKinesisStreamingDestination"),
            headers=[
                param[XAmzTargetDisableKinesisStreamingDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_kinesis_streaming_destination_error_mapper,
            request_options=request_options,
        )

    async def enable_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetEnableKinesisStreamingDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableKinesisStreamingDestinationErrorBody]:
        """Starts table data replication to the specified Kinesis data stream at a timestamp chosen during the enable
        workflow. If this operation doesn't return results immediately, use DescribeKinesisStreamingDestination to check
        if streaming to the Kinesis data stream is ACTIVE.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableKinesisStreamingDestination"),
            headers=[
                param[XAmzTargetEnableKinesisStreamingDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_kinesis_streaming_destination_error_mapper,
            request_options=request_options,
        )

    async def update_kinesis_streaming_destination(
        self,
        x_amz_target: XAmzTargetUpdateKinesisStreamingDestinationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateKinesisStreamingDestinationErrorBody]:
        """The command to update the Kinesis stream destination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateKinesisStreamingDestination"),
            headers=[
                param[XAmzTargetUpdateKinesisStreamingDestinationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_kinesis_streaming_destination_error_mapper,
            request_options=request_options,
        )

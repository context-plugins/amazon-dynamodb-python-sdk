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
from ..errors.list_tags_error import ListTagsErrorBody, list_tags_error_mapper
from ..errors.list_tags_of_resource_error import ListTagsOfResourceErrorBody, list_tags_of_resource_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_tags_api import XAmzTargetAmazonDynamoDbTagsApiOrStr
from ..models.enums.x_amz_target_list_tags_of_resource import XAmzTargetListTagsOfResourceOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def list_tags(
        self, x_amz_target: XAmzTargetAmazonDynamoDbTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List all of the tags for a DAX cluster. You can call ListTags up to 10 times per second, per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault InvalidARNFault; InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; ServiceLinkedRoleNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags(x_amz_target, request_options=request_options))

    def list_tags_of_resource(
        self, x_amz_target: XAmzTargetListTagsOfResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List all tags on an Amazon DynamoDB resource. You can call ListTagsOfResource up to 10 times per second, per
        account. For an overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_of_resource(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associate a set of tags with an Amazon DynamoDB resource. You can then activate these user-defined tags so
        that they appear on the Billing and Cost Management console for cost allocation tracking. You can call
        TagResource up to five times per second, per account. TagResource is an asynchronous operation. If you issue a
        ListTagsOfResource request immediately after a TagResource request, DynamoDB might return your previous tag set,
        if there was one, or an empty tag set. This is because ListTagsOfResource uses an eventually consistent query,
        and the metadata for your tags or table might not be available at that moment. Wait for a few seconds, and then
        try the ListTagsOfResource request again. The application or removal of tags using TagResource and UntagResource
        APIs is eventually consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an
        overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def list_tags(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List all of the tags for a DAX cluster. You can call ListTags up to 10 times per second, per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault InvalidARNFault; InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; ServiceLinkedRoleNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tags(x_amz_target, request_options=request_options))

    async def list_tags_of_resource(
        self,
        x_amz_target: XAmzTargetListTagsOfResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List all tags on an Amazon DynamoDB resource. You can call ListTagsOfResource up to 10 times per second, per
        account. For an overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB
        Developer Guide.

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
            await self._with_raw_response.list_tags_of_resource(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associate a set of tags with an Amazon DynamoDB resource. You can then activate these user-defined tags so
        that they appear on the Billing and Cost Management console for cost allocation tracking. You can call
        TagResource up to five times per second, per account. TagResource is an asynchronous operation. If you issue a
        ListTagsOfResource request immediately after a TagResource request, DynamoDB might return your previous tag set,
        if there was one, or an empty tag set. This is because ListTagsOfResource uses an eventually consistent query,
        and the metadata for your tags or table might not be available at that moment. Wait for a few seconds, and then
        try the ListTagsOfResource request again. The application or removal of tags using TagResource and UntagResource
        APIs is eventually consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an
        overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_tags(
        self, x_amz_target: XAmzTargetAmazonDynamoDbTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsErrorBody]:
        """List all of the tags for a DAX cluster. You can call ListTags up to 10 times per second, per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListTags"),
            headers=[
                param[XAmzTargetAmazonDynamoDbTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_error_mapper,
            request_options=request_options,
        )

    def list_tags_of_resource(
        self, x_amz_target: XAmzTargetListTagsOfResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsOfResourceErrorBody]:
        """List all tags on an Amazon DynamoDB resource. You can call ListTagsOfResource up to 10 times per second, per
        account. For an overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsOfResource"),
            headers=[
                param[XAmzTargetListTagsOfResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_of_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associate a set of tags with an Amazon DynamoDB resource. You can then activate these user-defined tags so
        that they appear on the Billing and Cost Management console for cost allocation tracking. You can call
        TagResource up to five times per second, per account. TagResource is an asynchronous operation. If you issue a
        ListTagsOfResource request immediately after a TagResource request, DynamoDB might return your previous tag set,
        if there was one, or an empty tag set. This is because ListTagsOfResource uses an eventually consistent query,
        and the metadata for your tags or table might not be available at that moment. Wait for a few seconds, and then
        try the ListTagsOfResource request again. The application or removal of tags using TagResource and UntagResource
        APIs is eventually consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an
        overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_tags(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsErrorBody]:
        """List all of the tags for a DAX cluster. You can call ListTags up to 10 times per second, per account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListTags"),
            headers=[
                param[XAmzTargetAmazonDynamoDbTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_error_mapper,
            request_options=request_options,
        )

    async def list_tags_of_resource(
        self,
        x_amz_target: XAmzTargetListTagsOfResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsOfResourceErrorBody]:
        """List all tags on an Amazon DynamoDB resource. You can call ListTagsOfResource up to 10 times per second, per
        account. For an overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsOfResource"),
            headers=[
                param[XAmzTargetListTagsOfResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_of_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associate a set of tags with an Amazon DynamoDB resource. You can then activate these user-defined tags so
        that they appear on the Billing and Cost Management console for cost allocation tracking. You can call
        TagResource up to five times per second, per account. TagResource is an asynchronous operation. If you issue a
        ListTagsOfResource request immediately after a TagResource request, DynamoDB might return your previous tag set,
        if there was one, or an empty tag set. This is because ListTagsOfResource uses an eventually consistent query,
        and the metadata for your tags or table might not be available at that moment. Wait for a few seconds, and then
        try the ListTagsOfResource request again. The application or removal of tags using TagResource and UntagResource
        APIs is eventually consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an
        overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

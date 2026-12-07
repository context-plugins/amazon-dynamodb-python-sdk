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
from ..errors.create_subnet_group_error import CreateSubnetGroupErrorBody, create_subnet_group_error_mapper
from ..errors.delete_subnet_group_error import DeleteSubnetGroupErrorBody, delete_subnet_group_error_mapper
from ..errors.describe_subnet_groups_error import DescribeSubnetGroupsErrorBody, describe_subnet_groups_error_mapper
from ..errors.update_subnet_group_error import UpdateSubnetGroupErrorBody, update_subnet_group_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_subnet_group_api import XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr
from ..models.enums.x_amz_target_delete_subnet_group import XAmzTargetDeleteSubnetGroupOrStr
from ..models.enums.x_amz_target_describe_subnet_groups import XAmzTargetDescribeSubnetGroupsOrStr
from ..models.enums.x_amz_target_update_subnet_group import XAmzTargetUpdateSubnetGroupOrStr
from ..server.server import Server


class SubnetGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubnetGroupApiWithRawResponse(client, server, auth)

    def create_subnet_group(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidSubnet; ServiceLinkedRoleNotFoundFault; SubnetGroupAlreadyExistsFault;
                SubnetGroupQuotaExceededFault; SubnetNotAllowedFault; SubnetQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_subnet_group(x_amz_target, request_options=request_options))

    def delete_subnet_group(
        self, x_amz_target: XAmzTargetDeleteSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a subnet group. You cannot delete a subnet group if it is associated with any DAX clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceLinkedRoleNotFoundFault; SubnetGroupInUseFault SubnetGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_subnet_group(x_amz_target, request_options=request_options))

    def describe_subnet_groups(
        self, x_amz_target: XAmzTargetDescribeSubnetGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of subnet group descriptions. If a subnet group name is specified, the list will contain only
        the description of that group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceLinkedRoleNotFoundFault SubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_subnet_groups(x_amz_target, request_options=request_options))

    def update_subnet_group(
        self, x_amz_target: XAmzTargetUpdateSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies an existing subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidSubnet; ServiceLinkedRoleNotFoundFault; SubnetInUse; SubnetNotAllowedFault;
                SubnetQuotaExceededFault SubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_subnet_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SubnetGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncSubnetGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubnetGroupApiWithRawResponse(client, server, auth)

    async def create_subnet_group(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidSubnet; ServiceLinkedRoleNotFoundFault; SubnetGroupAlreadyExistsFault;
                SubnetGroupQuotaExceededFault; SubnetNotAllowedFault; SubnetQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_subnet_group(x_amz_target, request_options=request_options))

    async def delete_subnet_group(
        self,
        x_amz_target: XAmzTargetDeleteSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a subnet group. You cannot delete a subnet group if it is associated with any DAX clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceLinkedRoleNotFoundFault; SubnetGroupInUseFault SubnetGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_subnet_group(x_amz_target, request_options=request_options))

    async def describe_subnet_groups(
        self,
        x_amz_target: XAmzTargetDescribeSubnetGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of subnet group descriptions. If a subnet group name is specified, the list will contain only
        the description of that group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceLinkedRoleNotFoundFault SubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_subnet_groups(x_amz_target, request_options=request_options)
        )

    async def update_subnet_group(
        self,
        x_amz_target: XAmzTargetUpdateSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidSubnet; ServiceLinkedRoleNotFoundFault; SubnetInUse; SubnetNotAllowedFault;
                SubnetQuotaExceededFault SubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_subnet_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSubnetGroupApiWithRawResponse:
        return self._with_raw_response


class SubnetGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_subnet_group(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSubnetGroupErrorBody]:
        """Creates a new subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateSubnetGroup"),
            headers=[
                param[XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_subnet_group_error_mapper,
            request_options=request_options,
        )

    def delete_subnet_group(
        self, x_amz_target: XAmzTargetDeleteSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteSubnetGroupErrorBody]:
        """Deletes a subnet group. You cannot delete a subnet group if it is associated with any DAX clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteSubnetGroup"),
            headers=[
                param[XAmzTargetDeleteSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_subnet_group_error_mapper,
            request_options=request_options,
        )

    def describe_subnet_groups(
        self, x_amz_target: XAmzTargetDescribeSubnetGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeSubnetGroupsErrorBody]:
        """Returns a list of subnet group descriptions. If a subnet group name is specified, the list will contain only
        the description of that group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeSubnetGroups"),
            headers=[
                param[XAmzTargetDescribeSubnetGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_subnet_groups_error_mapper,
            request_options=request_options,
        )

    def update_subnet_group(
        self, x_amz_target: XAmzTargetUpdateSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateSubnetGroupErrorBody]:
        """Modifies an existing subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateSubnetGroup"),
            headers=[
                param[XAmzTargetUpdateSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_subnet_group_error_mapper,
            request_options=request_options,
        )


class AsyncSubnetGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_subnet_group(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSubnetGroupErrorBody]:
        """Creates a new subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateSubnetGroup"),
            headers=[
                param[XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def delete_subnet_group(
        self,
        x_amz_target: XAmzTargetDeleteSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSubnetGroupErrorBody]:
        """Deletes a subnet group. You cannot delete a subnet group if it is associated with any DAX clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteSubnetGroup"),
            headers=[
                param[XAmzTargetDeleteSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def describe_subnet_groups(
        self,
        x_amz_target: XAmzTargetDescribeSubnetGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSubnetGroupsErrorBody]:
        """Returns a list of subnet group descriptions. If a subnet group name is specified, the list will contain only
        the description of that group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeSubnetGroups"),
            headers=[
                param[XAmzTargetDescribeSubnetGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_subnet_groups_error_mapper,
            request_options=request_options,
        )

    async def update_subnet_group(
        self,
        x_amz_target: XAmzTargetUpdateSubnetGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSubnetGroupErrorBody]:
        """Modifies an existing subnet group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateSubnetGroup"),
            headers=[
                param[XAmzTargetUpdateSubnetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_subnet_group_error_mapper,
            request_options=request_options,
        )

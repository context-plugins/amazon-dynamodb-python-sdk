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
from ..errors.create_parameter_group_error import CreateParameterGroupErrorBody, create_parameter_group_error_mapper
from ..errors.delete_parameter_group_error import DeleteParameterGroupErrorBody, delete_parameter_group_error_mapper
from ..errors.describe_parameter_groups_error import (
    DescribeParameterGroupsErrorBody,
    describe_parameter_groups_error_mapper,
)
from ..errors.update_parameter_group_error import UpdateParameterGroupErrorBody, update_parameter_group_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_parameter_group_api import (
    XAmzTargetAmazonDynamoDbParameterGroupApiOrStr,
)
from ..models.enums.x_amz_target_delete_parameter_group import XAmzTargetDeleteParameterGroupOrStr
from ..models.enums.x_amz_target_describe_parameter_groups import XAmzTargetDescribeParameterGroupsOrStr
from ..models.enums.x_amz_target_update_parameter_group import XAmzTargetUpdateParameterGroupOrStr
from ..server.server import Server


class ParameterGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ParameterGroupApiWithRawResponse(client, server, auth)

    def create_parameter_group(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbParameterGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new parameter group. A parameter group is a collection of parameters that you apply to all of the
        nodes in a DAX cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterGroupStateFault;
                InvalidParameterValueException; ParameterGroupAlreadyExistsFault; ParameterGroupQuotaExceededFault;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_parameter_group(x_amz_target, request_options=request_options))

    def delete_parameter_group(
        self, x_amz_target: XAmzTargetDeleteParameterGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified parameter group. You cannot delete a parameter group if it is associated with any DAX
        clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterGroupStateFault;
                InvalidParameterValueException; ServiceLinkedRoleNotFoundFault ParameterGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_parameter_group(x_amz_target, request_options=request_options))

    def describe_parameter_groups(
        self,
        x_amz_target: XAmzTargetDescribeParameterGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of parameter group descriptions. If a parameter group name is specified, the list will contain
        only the descriptions for that group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_parameter_groups(x_amz_target, request_options=request_options))

    def update_parameter_group(
        self, x_amz_target: XAmzTargetUpdateParameterGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the parameters of a parameter group. You can modify up to 20 parameters in a single request by
        submitting a list parameter name and value pairs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterGroupStateFault;
                InvalidParameterValueException; ServiceLinkedRoleNotFoundFault ParameterGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_parameter_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ParameterGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncParameterGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncParameterGroupApiWithRawResponse(client, server, auth)

    async def create_parameter_group(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbParameterGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new parameter group. A parameter group is a collection of parameters that you apply to all of the
        nodes in a DAX cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterGroupStateFault;
                InvalidParameterValueException; ParameterGroupAlreadyExistsFault; ParameterGroupQuotaExceededFault;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_parameter_group(x_amz_target, request_options=request_options)
        )

    async def delete_parameter_group(
        self,
        x_amz_target: XAmzTargetDeleteParameterGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified parameter group. You cannot delete a parameter group if it is associated with any DAX
        clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterGroupStateFault;
                InvalidParameterValueException; ServiceLinkedRoleNotFoundFault ParameterGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_parameter_group(x_amz_target, request_options=request_options)
        )

    async def describe_parameter_groups(
        self,
        x_amz_target: XAmzTargetDescribeParameterGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of parameter group descriptions. If a parameter group name is specified, the list will contain
        only the descriptions for that group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_parameter_groups(x_amz_target, request_options=request_options)
        )

    async def update_parameter_group(
        self,
        x_amz_target: XAmzTargetUpdateParameterGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a parameter group. You can modify up to 20 parameters in a single request by
        submitting a list parameter name and value pairs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterGroupStateFault;
                InvalidParameterValueException; ServiceLinkedRoleNotFoundFault ParameterGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_parameter_group(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncParameterGroupApiWithRawResponse:
        return self._with_raw_response


class ParameterGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_parameter_group(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbParameterGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateParameterGroupErrorBody]:
        """Creates a new parameter group. A parameter group is a collection of parameters that you apply to all of the
        nodes in a DAX cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateParameterGroup"),
            headers=[
                param[XAmzTargetAmazonDynamoDbParameterGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_parameter_group_error_mapper,
            request_options=request_options,
        )

    def delete_parameter_group(
        self, x_amz_target: XAmzTargetDeleteParameterGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteParameterGroupErrorBody]:
        """Deletes the specified parameter group. You cannot delete a parameter group if it is associated with any DAX
        clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteParameterGroup"),
            headers=[
                param[XAmzTargetDeleteParameterGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_parameter_group_error_mapper,
            request_options=request_options,
        )

    def describe_parameter_groups(
        self,
        x_amz_target: XAmzTargetDescribeParameterGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeParameterGroupsErrorBody]:
        """Returns a list of parameter group descriptions. If a parameter group name is specified, the list will contain
        only the descriptions for that group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeParameterGroups"),
            headers=[
                param[XAmzTargetDescribeParameterGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_parameter_groups_error_mapper,
            request_options=request_options,
        )

    def update_parameter_group(
        self, x_amz_target: XAmzTargetUpdateParameterGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateParameterGroupErrorBody]:
        """Modifies the parameters of a parameter group. You can modify up to 20 parameters in a single request by
        submitting a list parameter name and value pairs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateParameterGroup"),
            headers=[
                param[XAmzTargetUpdateParameterGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_parameter_group_error_mapper,
            request_options=request_options,
        )


class AsyncParameterGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_parameter_group(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbParameterGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateParameterGroupErrorBody]:
        """Creates a new parameter group. A parameter group is a collection of parameters that you apply to all of the
        nodes in a DAX cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateParameterGroup"),
            headers=[
                param[XAmzTargetAmazonDynamoDbParameterGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def delete_parameter_group(
        self,
        x_amz_target: XAmzTargetDeleteParameterGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteParameterGroupErrorBody]:
        """Deletes the specified parameter group. You cannot delete a parameter group if it is associated with any DAX
        clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteParameterGroup"),
            headers=[
                param[XAmzTargetDeleteParameterGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def describe_parameter_groups(
        self,
        x_amz_target: XAmzTargetDescribeParameterGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeParameterGroupsErrorBody]:
        """Returns a list of parameter group descriptions. If a parameter group name is specified, the list will contain
        only the descriptions for that group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeParameterGroups"),
            headers=[
                param[XAmzTargetDescribeParameterGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_parameter_groups_error_mapper,
            request_options=request_options,
        )

    async def update_parameter_group(
        self,
        x_amz_target: XAmzTargetUpdateParameterGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateParameterGroupErrorBody]:
        """Modifies the parameters of a parameter group. You can modify up to 20 parameters in a single request by
        submitting a list parameter name and value pairs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateParameterGroup"),
            headers=[
                param[XAmzTargetUpdateParameterGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_parameter_group_error_mapper,
            request_options=request_options,
        )

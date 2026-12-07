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
from ..errors.delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from ..errors.get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from ..errors.put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_resource_policies_api import (
    XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr,
)
from ..models.enums.x_amz_target_get_resource_policy import XAmzTargetGetResourcePolicyOrStr
from ..models.enums.x_amz_target_put_resource_policy import XAmzTargetPutResourcePolicyOrStr
from ..server.server import Server


class ResourcePolicies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourcePoliciesWithRawResponse(client, server, auth)

    def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the resource-based policy attached to the resource, which can be a table or stream.
        DeleteResourcePolicy is an idempotent operation; running it multiple times on the same resource doesn't result
        in an error response, unless you specify an ExpectedRevisionId, which will then return a
        PolicyNotFoundException. To make sure that you don't inadvertently lock yourself out of your own resources, the
        root principal in your Amazon Web Services account can perform DeleteResourcePolicy requests, even if your
        resource-based policy explicitly denies the root principal's access. DeleteResourcePolicy is an asynchronous
        operation. If you issue a GetResourcePolicy request immediately after running the DeleteResourcePolicy request,
        DynamoDB might still return the deleted policy. This is because the policy for your resource might not have been
        deleted yet. Wait for a few seconds, and then try the GetResourcePolicy request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; PolicyNotFoundException;
                ResourceInUseException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_resource_policy(x_amz_target, request_options=request_options))

    def get_resource_policy(
        self, x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the resource-based policy document attached to the resource, which can be a table or stream, in JSON
        format. GetResourcePolicy follows an eventually consistent model. The following list describes the outcomes when
        you issue the GetResourcePolicy request immediately after issuing another request: If you issue a
        GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return a
        PolicyNotFoundException. If you issue a GetResourcePolicyrequest immediately after a DeleteResourcePolicy
        request, DynamoDB might return the policy that was present before the deletion request. If you issue a
        GetResourcePolicy request immediately after a CreateTable request, which includes a resource-based policy,
        DynamoDB might return a ResourceNotFoundException or a PolicyNotFoundException. Because GetResourcePolicy uses
        an eventually consistent query, the metadata for your policy or table might not be available at that moment.
        Wait for a few seconds, and then retry the GetResourcePolicy request. After a GetResourcePolicy request returns
        a policy created using the PutResourcePolicy request, the policy will be applied in the authorization of
        requests to the resource. Beca

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException PolicyNotFoundException; ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy(x_amz_target, request_options=request_options))

    def put_resource_policy(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Attaches a resource-based policy document to the resource, which can be a table or stream. When you attach a
        resource-based policy using this API, the policy application is eventually consistent . PutResourcePolicy is an
        idempotent operation; running it multiple times on the same resource using the same policy document will return
        the same revision ID. If you specify an ExpectedRevisionId that doesn't match the current policy's RevisionId,
        the PolicyNotFoundException will be returned. PutResourcePolicy is an asynchronous operation. If you issue a
        GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return your previous
        policy, if there was one, or return the PolicyNotFoundException. This is because GetResourcePolicy uses an
        eventually consistent query, and the metadata for your policy or table might not be available at that moment.
        Wait for a few seconds, and then try the GetResourcePolicy request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; PolicyNotFoundException;
                ResourceInUseException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_resource_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ResourcePoliciesWithRawResponse:
        return self._with_raw_response


class AsyncResourcePolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourcePoliciesWithRawResponse(client, server, auth)

    async def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the resource-based policy attached to the resource, which can be a table or stream.
        DeleteResourcePolicy is an idempotent operation; running it multiple times on the same resource doesn't result
        in an error response, unless you specify an ExpectedRevisionId, which will then return a
        PolicyNotFoundException. To make sure that you don't inadvertently lock yourself out of your own resources, the
        root principal in your Amazon Web Services account can perform DeleteResourcePolicy requests, even if your
        resource-based policy explicitly denies the root principal's access. DeleteResourcePolicy is an asynchronous
        operation. If you issue a GetResourcePolicy request immediately after running the DeleteResourcePolicy request,
        DynamoDB might still return the deleted policy. This is because the policy for your resource might not have been
        deleted yet. Wait for a few seconds, and then try the GetResourcePolicy request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; PolicyNotFoundException;
                ResourceInUseException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_policy(x_amz_target, request_options=request_options)
        )

    async def get_resource_policy(
        self,
        x_amz_target: XAmzTargetGetResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the resource-based policy document attached to the resource, which can be a table or stream, in JSON
        format. GetResourcePolicy follows an eventually consistent model. The following list describes the outcomes when
        you issue the GetResourcePolicy request immediately after issuing another request: If you issue a
        GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return a
        PolicyNotFoundException. If you issue a GetResourcePolicyrequest immediately after a DeleteResourcePolicy
        request, DynamoDB might return the policy that was present before the deletion request. If you issue a
        GetResourcePolicy request immediately after a CreateTable request, which includes a resource-based policy,
        DynamoDB might return a ResourceNotFoundException or a PolicyNotFoundException. Because GetResourcePolicy uses
        an eventually consistent query, the metadata for your policy or table might not be available at that moment.
        Wait for a few seconds, and then retry the GetResourcePolicy request. After a GetResourcePolicy request returns
        a policy created using the PutResourcePolicy request, the policy will be applied in the authorization of
        requests to the resource. Beca

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException PolicyNotFoundException; ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy(x_amz_target, request_options=request_options))

    async def put_resource_policy(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a resource-based policy document to the resource, which can be a table or stream. When you attach a
        resource-based policy using this API, the policy application is eventually consistent . PutResourcePolicy is an
        idempotent operation; running it multiple times on the same resource using the same policy document will return
        the same revision ID. If you specify an ExpectedRevisionId that doesn't match the current policy's RevisionId,
        the PolicyNotFoundException will be returned. PutResourcePolicy is an asynchronous operation. If you issue a
        GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return your previous
        policy, if there was one, or return the PolicyNotFoundException. This is because GetResourcePolicy uses an
        eventually consistent query, and the metadata for your policy or table might not be available at that moment.
        Wait for a few seconds, and then try the GetResourcePolicy request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; PolicyNotFoundException;
                ResourceInUseException; ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_resource_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncResourcePoliciesWithRawResponse:
        return self._with_raw_response


class ResourcePoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourcePolicyErrorBody]:
        """Deletes the resource-based policy attached to the resource, which can be a table or stream.
        DeleteResourcePolicy is an idempotent operation; running it multiple times on the same resource doesn't result
        in an error response, unless you specify an ExpectedRevisionId, which will then return a
        PolicyNotFoundException. To make sure that you don't inadvertently lock yourself out of your own resources, the
        root principal in your Amazon Web Services account can perform DeleteResourcePolicy requests, even if your
        resource-based policy explicitly denies the root principal's access. DeleteResourcePolicy is an asynchronous
        operation. If you issue a GetResourcePolicy request immediately after running the DeleteResourcePolicy request,
        DynamoDB might still return the deleted policy. This is because the policy for your resource might not have been
        deleted yet. Wait for a few seconds, and then try the GetResourcePolicy request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy(
        self, x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Returns the resource-based policy document attached to the resource, which can be a table or stream, in JSON
        format. GetResourcePolicy follows an eventually consistent model. The following list describes the outcomes when
        you issue the GetResourcePolicy request immediately after issuing another request: If you issue a
        GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return a
        PolicyNotFoundException. If you issue a GetResourcePolicyrequest immediately after a DeleteResourcePolicy
        request, DynamoDB might return the policy that was present before the deletion request. If you issue a
        GetResourcePolicy request immediately after a CreateTable request, which includes a resource-based policy,
        DynamoDB might return a ResourceNotFoundException or a PolicyNotFoundException. Because GetResourcePolicy uses
        an eventually consistent query, the metadata for your policy or table might not be available at that moment.
        Wait for a few seconds, and then retry the GetResourcePolicy request. After a GetResourcePolicy request returns
        a policy created using the PutResourcePolicy request, the policy will be applied in the authorization of
        requests to the resource. Beca

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourcePolicy"),
            headers=[
                param[XAmzTargetGetResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutResourcePolicyErrorBody]:
        """Attaches a resource-based policy document to the resource, which can be a table or stream. When you attach a
        resource-based policy using this API, the policy application is eventually consistent . PutResourcePolicy is an
        idempotent operation; running it multiple times on the same resource using the same policy document will return
        the same revision ID. If you specify an ExpectedRevisionId that doesn't match the current policy's RevisionId,
        the PolicyNotFoundException will be returned. PutResourcePolicy is an asynchronous operation. If you issue a
        GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return your previous
        policy, if there was one, or return the PolicyNotFoundException. This is because GetResourcePolicy uses an
        eventually consistent query, and the metadata for your policy or table might not be available at that moment.
        Wait for a few seconds, and then try the GetResourcePolicy request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )


class AsyncResourcePoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourcePolicyErrorBody]:
        """Deletes the resource-based policy attached to the resource, which can be a table or stream.
        DeleteResourcePolicy is an idempotent operation; running it multiple times on the same resource doesn't result
        in an error response, unless you specify an ExpectedRevisionId, which will then return a
        PolicyNotFoundException. To make sure that you don't inadvertently lock yourself out of your own resources, the
        root principal in your Amazon Web Services account can perform DeleteResourcePolicy requests, even if your
        resource-based policy explicitly denies the root principal's access. DeleteResourcePolicy is an asynchronous
        operation. If you issue a GetResourcePolicy request immediately after running the DeleteResourcePolicy request,
        DynamoDB might still return the deleted policy. This is because the policy for your resource might not have been
        deleted yet. Wait for a few seconds, and then try the GetResourcePolicy request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy(
        self,
        x_amz_target: XAmzTargetGetResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Returns the resource-based policy document attached to the resource, which can be a table or stream, in JSON
        format. GetResourcePolicy follows an eventually consistent model. The following list describes the outcomes when
        you issue the GetResourcePolicy request immediately after issuing another request: If you issue a
        GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return a
        PolicyNotFoundException. If you issue a GetResourcePolicyrequest immediately after a DeleteResourcePolicy
        request, DynamoDB might return the policy that was present before the deletion request. If you issue a
        GetResourcePolicy request immediately after a CreateTable request, which includes a resource-based policy,
        DynamoDB might return a ResourceNotFoundException or a PolicyNotFoundException. Because GetResourcePolicy uses
        an eventually consistent query, the metadata for your policy or table might not be available at that moment.
        Wait for a few seconds, and then retry the GetResourcePolicy request. After a GetResourcePolicy request returns
        a policy created using the PutResourcePolicy request, the policy will be applied in the authorization of
        requests to the resource. Beca

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourcePolicy"),
            headers=[
                param[XAmzTargetGetResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutResourcePolicyErrorBody]:
        """Attaches a resource-based policy document to the resource, which can be a table or stream. When you attach a
        resource-based policy using this API, the policy application is eventually consistent . PutResourcePolicy is an
        idempotent operation; running it multiple times on the same resource using the same policy document will return
        the same revision ID. If you specify an ExpectedRevisionId that doesn't match the current policy's RevisionId,
        the PolicyNotFoundException will be returned. PutResourcePolicy is an asynchronous operation. If you issue a
        GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return your previous
        policy, if there was one, or return the PolicyNotFoundException. This is because GetResourcePolicy uses an
        eventually consistent query, and the metadata for your policy or table might not be available at that moment.
        Wait for a few seconds, and then try the GetResourcePolicy request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )

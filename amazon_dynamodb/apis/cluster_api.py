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
from ..errors.create_cluster_error import CreateClusterErrorBody, create_cluster_error_mapper
from ..errors.delete_cluster_error import DeleteClusterErrorBody, delete_cluster_error_mapper
from ..errors.describe_clusters_error import DescribeClustersErrorBody, describe_clusters_error_mapper
from ..errors.update_cluster_error import UpdateClusterErrorBody, update_cluster_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_cluster_api import XAmzTargetAmazonDynamoDbClusterApiOrStr
from ..models.enums.x_amz_target_delete_cluster import XAmzTargetDeleteClusterOrStr
from ..models.enums.x_amz_target_describe_clusters import XAmzTargetDescribeClustersOrStr
from ..models.enums.x_amz_target_update_cluster import XAmzTargetUpdateClusterOrStr
from ..server.server import Server


class ClusterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClusterApiWithRawResponse(client, server, auth)

    def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbClusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a DAX cluster. All nodes in the cluster run the same DAX caching software.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterAlreadyExistsFault; ClusterQuotaForCustomerExceededFault; InsufficientClusterCapacityFault;
                InvalidClusterStateFault; InvalidParameterCombinationException; InvalidParameterGroupStateFault;
                InvalidParameterValueException; InvalidVPCNetworkStateFault; NodeQuotaForClusterExceededFault;
                NodeQuotaForCustomerExceededFault; ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded
                ParameterGroupNotFoundFault; SubnetGroupNotFoundFault ServiceQuotaExceededException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_cluster(x_amz_target, request_options=request_options))

    def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a previously provisioned DAX cluster. DeleteCluster deletes all associated nodes, node endpoints and
        the DAX cluster itself. When you receive a successful response from this action, DAX immediately begins deleting
        the cluster; you cannot cancel or revert this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault InvalidClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_cluster(x_amz_target, request_options=request_options))

    def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all provisioned DAX clusters if no cluster identifier is specified, or about a
        specific DAX cluster if a cluster identifier is supplied. If the cluster is in the CREATING state, only cluster
        level information will be displayed until all of the nodes are successfully provisioned. If the cluster is in
        the DELETING state, only cluster level information will be displayed. If nodes are currently being added to the
        DAX cluster, node endpoint information and creation time for the additional nodes will not be displayed until
        they are completely provisioned. When the DAX cluster state is available, the cluster is ready for use. If nodes
        are currently being removed from the DAX cluster, no endpoint information for the removed nodes is displayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_clusters(x_amz_target, request_options=request_options))

    def update_cluster(
        self, x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the settings for a DAX cluster. You can use this action to change one or more cluster configuration
        parameters by specifying the parameters and the new values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault; ParameterGroupNotFoundFault InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterGroupStateFault; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ClusterApiWithRawResponse:
        return self._with_raw_response


class AsyncClusterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClusterApiWithRawResponse(client, server, auth)

    async def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbClusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a DAX cluster. All nodes in the cluster run the same DAX caching software.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterAlreadyExistsFault; ClusterQuotaForCustomerExceededFault; InsufficientClusterCapacityFault;
                InvalidClusterStateFault; InvalidParameterCombinationException; InvalidParameterGroupStateFault;
                InvalidParameterValueException; InvalidVPCNetworkStateFault; NodeQuotaForClusterExceededFault;
                NodeQuotaForCustomerExceededFault; ServiceLinkedRoleNotFoundFault; TagQuotaPerResourceExceeded
                ParameterGroupNotFoundFault; SubnetGroupNotFoundFault ServiceQuotaExceededException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_cluster(x_amz_target, request_options=request_options))

    async def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a previously provisioned DAX cluster. DeleteCluster deletes all associated nodes, node endpoints and
        the DAX cluster itself. When you receive a successful response from this action, DAX immediately begins deleting
        the cluster; you cannot cancel or revert this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault InvalidClusterStateFault; InvalidParameterCombinationException;
                InvalidParameterValueException; ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_cluster(x_amz_target, request_options=request_options))

    async def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all provisioned DAX clusters if no cluster identifier is specified, or about a
        specific DAX cluster if a cluster identifier is supplied. If the cluster is in the CREATING state, only cluster
        level information will be displayed until all of the nodes are successfully provisioned. If the cluster is in
        the DELETING state, only cluster level information will be displayed. If nodes are currently being added to the
        DAX cluster, node endpoint information and creation time for the additional nodes will not be displayed until
        they are completely provisioned. When the DAX cluster state is available, the cluster is ready for use. If nodes
        are currently being removed from the DAX cluster, no endpoint information for the removed nodes is displayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_clusters(x_amz_target, request_options=request_options))

    async def update_cluster(
        self, x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the settings for a DAX cluster. You can use this action to change one or more cluster configuration
        parameters by specifying the parameters and the new values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault; ParameterGroupNotFoundFault InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterGroupStateFault; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncClusterApiWithRawResponse:
        return self._with_raw_response


class ClusterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbClusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateClusterErrorBody]:
        """Creates a DAX cluster. All nodes in the cluster run the same DAX caching software.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateCluster"),
            headers=[
                param[XAmzTargetAmazonDynamoDbClusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteClusterErrorBody]:
        """Deletes a previously provisioned DAX cluster. DeleteCluster deletes all associated nodes, node endpoints and
        the DAX cluster itself. When you receive a successful response from this action, DAX immediately begins deleting
        the cluster; you cannot cancel or revert this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteCluster"),
            headers=[
                param[XAmzTargetDeleteClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeClustersErrorBody]:
        """Returns information about all provisioned DAX clusters if no cluster identifier is specified, or about a
        specific DAX cluster if a cluster identifier is supplied. If the cluster is in the CREATING state, only cluster
        level information will be displayed until all of the nodes are successfully provisioned. If the cluster is in
        the DELETING state, only cluster level information will be displayed. If nodes are currently being added to the
        DAX cluster, node endpoint information and creation time for the additional nodes will not be displayed until
        they are completely provisioned. When the DAX cluster state is available, the cluster is ready for use. If nodes
        are currently being removed from the DAX cluster, no endpoint information for the removed nodes is displayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeClusters"),
            headers=[
                param[XAmzTargetDescribeClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_clusters_error_mapper,
            request_options=request_options,
        )

    def update_cluster(
        self, x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateClusterErrorBody]:
        """Modifies the settings for a DAX cluster. You can use this action to change one or more cluster configuration
        parameters by specifying the parameters and the new values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateCluster"),
            headers=[
                param[XAmzTargetUpdateClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncClusterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbClusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateClusterErrorBody]:
        """Creates a DAX cluster. All nodes in the cluster run the same DAX caching software.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateCluster"),
            headers=[
                param[XAmzTargetAmazonDynamoDbClusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    async def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteClusterErrorBody]:
        """Deletes a previously provisioned DAX cluster. DeleteCluster deletes all associated nodes, node endpoints and
        the DAX cluster itself. When you receive a successful response from this action, DAX immediately begins deleting
        the cluster; you cannot cancel or revert this action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteCluster"),
            headers=[
                param[XAmzTargetDeleteClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    async def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeClustersErrorBody]:
        """Returns information about all provisioned DAX clusters if no cluster identifier is specified, or about a
        specific DAX cluster if a cluster identifier is supplied. If the cluster is in the CREATING state, only cluster
        level information will be displayed until all of the nodes are successfully provisioned. If the cluster is in
        the DELETING state, only cluster level information will be displayed. If nodes are currently being added to the
        DAX cluster, node endpoint information and creation time for the additional nodes will not be displayed until
        they are completely provisioned. When the DAX cluster state is available, the cluster is ready for use. If nodes
        are currently being removed from the DAX cluster, no endpoint information for the removed nodes is displayed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeClusters"),
            headers=[
                param[XAmzTargetDescribeClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_clusters_error_mapper,
            request_options=request_options,
        )

    async def update_cluster(
        self, x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateClusterErrorBody]:
        """Modifies the settings for a DAX cluster. You can use this action to change one or more cluster configuration
        parameters by specifying the parameters and the new values.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateCluster"),
            headers=[
                param[XAmzTargetUpdateClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )

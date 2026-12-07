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
from ..errors.decrease_replication_factor2_error import (
    DecreaseReplicationFactor2ErrorBody,
    decrease_replication_factor2_error_mapper,
)
from ..errors.describe_default_parameters_error import (
    DescribeDefaultParametersErrorBody,
    describe_default_parameters_error_mapper,
)
from ..errors.describe_events_error import DescribeEventsErrorBody, describe_events_error_mapper
from ..errors.describe_parameters_error import DescribeParametersErrorBody, describe_parameters_error_mapper
from ..errors.describe_stream_error import DescribeStreamErrorBody, describe_stream_error_mapper
from ..errors.get_records_error import GetRecordsErrorBody, get_records_error_mapper
from ..errors.get_shard_iterator_error import GetShardIteratorErrorBody, get_shard_iterator_error_mapper
from ..errors.increase_replication_factor2_error import (
    IncreaseReplicationFactor2ErrorBody,
    increase_replication_factor2_error_mapper,
)
from ..errors.list_streams_error import ListStreamsErrorBody, list_streams_error_mapper
from ..errors.reboot_node2_error import RebootNode2ErrorBody, reboot_node2_error_mapper
from ..errors.search_vectors_error import SearchVectorsErrorBody, search_vectors_error_mapper
from ..errors.start_bulk_put_items_error import StartBulkPutItemsErrorBody, start_bulk_put_items_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.enums.x_amz_target_decrease_replication_factor import XAmzTargetDecreaseReplicationFactorOrStr
from ..models.enums.x_amz_target_describe_default_parameters import XAmzTargetDescribeDefaultParametersOrStr
from ..models.enums.x_amz_target_describe_events import XAmzTargetDescribeEventsOrStr
from ..models.enums.x_amz_target_describe_parameters import XAmzTargetDescribeParametersOrStr
from ..models.enums.x_amz_target_describe_stream import XAmzTargetDescribeStreamOrStr
from ..models.enums.x_amz_target_get_records import XAmzTargetGetRecordsOrStr
from ..models.enums.x_amz_target_get_shard_iterator import XAmzTargetGetShardIteratorOrStr
from ..models.enums.x_amz_target_increase_replication_factor import XAmzTargetIncreaseReplicationFactorOrStr
from ..models.enums.x_amz_target_list_streams import XAmzTargetListStreamsOrStr
from ..models.enums.x_amz_target_reboot_node import XAmzTargetRebootNodeOrStr
from ..models.enums.x_amz_target_search_vectors import XAmzTargetSearchVectorsOrStr
from ..models.enums.x_amz_target_start_bulk_put_items import XAmzTargetStartBulkPutItemsOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def decrease_replication_factor2(
        self,
        x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more nodes from a DAX cluster. You cannot use DecreaseReplicationFactor to remove the last
        node in a DAX cluster. If you need to do this, use DeleteCluster instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault; NodeNotFoundFault InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; ServiceLinkedRoleNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.decrease_replication_factor2(x_amz_target, request_options=request_options)
        )

    def describe_default_parameters(
        self,
        x_amz_target: XAmzTargetDescribeDefaultParametersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default system parameter information for the DAX caching software.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_default_parameters(x_amz_target, request_options=request_options)
        )

    def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns events related to DAX clusters and parameter groups. You can obtain events specific to a particular
        DAX cluster or parameter group by providing the name as a parameter. By default, only the events occurring
        within the last 24 hours are returned; however, you can retrieve up to 14 days' worth of events if necessary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_events(x_amz_target, request_options=request_options))

    def describe_parameters(
        self, x_amz_target: XAmzTargetDescribeParametersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the detailed parameter list for a particular parameter group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_parameters(x_amz_target, request_options=request_options))

    def describe_stream(
        self, x_amz_target: XAmzTargetDescribeStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a stream, including the current status of the stream, its Amazon Resource Name
        (ARN), the composition of its shards, and its corresponding DynamoDB table. You can call DescribeStream at a
        maximum rate of 10 times per second. Each shard in the stream has a SequenceNumberRange associated with it. If
        the SequenceNumberRange has a StartingSequenceNumber but no EndingSequenceNumber, then the shard is still open
        (able to receive more stream records). If both StartingSequenceNumber and EndingSequenceNumber are present, then
        that shard is closed and can no longer receive more data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_stream(x_amz_target, request_options=request_options))

    def get_records(
        self, x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the stream records from a given shard. Specify a shard iterator using the ShardIterator parameter.
        The shard iterator specifies the position in the shard from which you want to start reading stream records
        sequentially. If there are no stream records available in the portion of the shard that the iterator points to,
        GetRecords returns an empty list. Note that it might take multiple calls to get to a portion of the shard that
        contains stream records. GetRecords can retrieve a maximum of 1 MB of data or 1000 stream records, whichever
        comes first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredIteratorException; LimitExceededException; ResourceNotFoundException;
                TrimmedDataAccessException InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_records(x_amz_target, request_options=request_options))

    def get_shard_iterator(
        self, x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a shard iterator. A shard iterator provides information about how to retrieve the stream records from
        within a shard. Use the shard iterator in a subsequent GetRecords request to read the stream records from the
        shard. A shard iterator expires 15 minutes after it is returned to the requester.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException; TrimmedDataAccessException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_shard_iterator(x_amz_target, request_options=request_options))

    def increase_replication_factor2(
        self,
        x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more nodes to a DAX cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault InsufficientClusterCapacityFault; InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidVPCNetworkStateFault;
                NodeQuotaForClusterExceededFault; NodeQuotaForCustomerExceededFault; ServiceLinkedRoleNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.increase_replication_factor2(x_amz_target, request_options=request_options)
        )

    def list_streams(
        self, x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of stream ARNs associated with the current account and endpoint. If the TableName parameter
        is present, then ListStreams will return only the streams ARNs for that table. You can call ListStreams at a
        maximum rate of 5 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_streams(x_amz_target, request_options=request_options))

    def reboot_node2(
        self, x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Reboots a single node of a DAX cluster. The reboot action takes place as soon as possible. During the reboot,
        the node status is set to REBOOTING. RebootNode restarts the DAX engine process and does not remove the contents
        of the cache.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault; NodeNotFoundFault InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; ServiceLinkedRoleNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reboot_node2(x_amz_target, request_options=request_options))

    def search_vectors(
        self, x_amz_target: XAmzTargetSearchVectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Performs a vector similarity search on a vector index associated with an Amazon DynamoDB table, and returns
        the most similar items sorted by similarity score based on the distance function configured for the index. Score
        interpretation depends on the distance function: COSINE - Returns the items with the k smallest scores. Scores
        range from 0 (identical) to 2 (opposite). Lower scores indicate higher similarity. EUCLIDEAN - Returns the items
        with the k smallest scores. Scores represent the Euclidean distance between vectors. Lower scores indicate
        higher similarity. DOT_PRODUCT - Returns the items with the k highest scores. Higher scores indicate higher
        similarity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.search_vectors(x_amz_target, request_options=request_options))

    def start_bulk_put_items(
        self, x_amz_target: XAmzTargetStartBulkPutItemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts an asynchronous bulk operation that reads items from Amazon S3 and writes them to an existing DynamoDB
        table, so you can efficiently load or migrate large datasets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentParameterMismatchException; LimitExceededException; ResourceInUseException;
                ResourceNotFoundException InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_bulk_put_items(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the association of tags from an Amazon DynamoDB resource. You can call UntagResource up to five times
        per second, per account. UntagResource is an asynchronous operation. If you issue a ListTagsOfResource request
        immediately after an UntagResource request, DynamoDB might return your previous tag set, if there was one, or an
        empty tag set. This is because ListTagsOfResource uses an eventually consistent query, and the metadata for your
        tags or table might not be available at that moment. Wait for a few seconds, and then try the ListTagsOfResource
        request again. The application or removal of tags using TagResource and UntagResource APIs is eventually
        consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an overview on tagging
        DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def decrease_replication_factor2(
        self,
        x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more nodes from a DAX cluster. You cannot use DecreaseReplicationFactor to remove the last
        node in a DAX cluster. If you need to do this, use DeleteCluster instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault; NodeNotFoundFault InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; ServiceLinkedRoleNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.decrease_replication_factor2(x_amz_target, request_options=request_options)
        )

    async def describe_default_parameters(
        self,
        x_amz_target: XAmzTargetDescribeDefaultParametersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default system parameter information for the DAX caching software.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_default_parameters(x_amz_target, request_options=request_options)
        )

    async def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns events related to DAX clusters and parameter groups. You can obtain events specific to a particular
        DAX cluster or parameter group by providing the name as a parameter. By default, only the events occurring
        within the last 24 hours are returned; however, you can retrieve up to 14 days' worth of events if necessary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_events(x_amz_target, request_options=request_options))

    async def describe_parameters(
        self,
        x_amz_target: XAmzTargetDescribeParametersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the detailed parameter list for a particular parameter group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterCombinationException; InvalidParameterValueException;
                ServiceLinkedRoleNotFoundFault ParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_parameters(x_amz_target, request_options=request_options))

    async def describe_stream(
        self, x_amz_target: XAmzTargetDescribeStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a stream, including the current status of the stream, its Amazon Resource Name
        (ARN), the composition of its shards, and its corresponding DynamoDB table. You can call DescribeStream at a
        maximum rate of 10 times per second. Each shard in the stream has a SequenceNumberRange associated with it. If
        the SequenceNumberRange has a StartingSequenceNumber but no EndingSequenceNumber, then the shard is still open
        (able to receive more stream records). If both StartingSequenceNumber and EndingSequenceNumber are present, then
        that shard is closed and can no longer receive more data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_stream(x_amz_target, request_options=request_options))

    async def get_records(
        self, x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the stream records from a given shard. Specify a shard iterator using the ShardIterator parameter.
        The shard iterator specifies the position in the shard from which you want to start reading stream records
        sequentially. If there are no stream records available in the portion of the shard that the iterator points to,
        GetRecords returns an empty list. Note that it might take multiple calls to get to a portion of the shard that
        contains stream records. GetRecords can retrieve a maximum of 1 MB of data or 1000 stream records, whichever
        comes first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExpiredIteratorException; LimitExceededException; ResourceNotFoundException;
                TrimmedDataAccessException InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_records(x_amz_target, request_options=request_options))

    async def get_shard_iterator(
        self, x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a shard iterator. A shard iterator provides information about how to retrieve the stream records from
        within a shard. Use the shard iterator in a subsequent GetRecords request to read the stream records from the
        shard. A shard iterator expires 15 minutes after it is returned to the requester.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException; TrimmedDataAccessException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_shard_iterator(x_amz_target, request_options=request_options))

    async def increase_replication_factor2(
        self,
        x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more nodes to a DAX cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault InsufficientClusterCapacityFault; InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; InvalidVPCNetworkStateFault;
                NodeQuotaForClusterExceededFault; NodeQuotaForCustomerExceededFault; ServiceLinkedRoleNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.increase_replication_factor2(x_amz_target, request_options=request_options)
        )

    async def list_streams(
        self, x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of stream ARNs associated with the current account and endpoint. If the TableName parameter
        is present, then ListStreams will return only the streams ARNs for that table. You can call ListStreams at a
        maximum rate of 5 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_streams(x_amz_target, request_options=request_options))

    async def reboot_node2(
        self, x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Reboots a single node of a DAX cluster. The reboot action takes place as soon as possible. During the reboot,
        the node status is set to REBOOTING. RebootNode restarts the DAX engine process and does not remove the contents
        of the cache.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClusterNotFoundFault; NodeNotFoundFault InvalidClusterStateFault;
                InvalidParameterCombinationException; InvalidParameterValueException; ServiceLinkedRoleNotFoundFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reboot_node2(x_amz_target, request_options=request_options))

    async def search_vectors(
        self, x_amz_target: XAmzTargetSearchVectorsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Performs a vector similarity search on a vector index associated with an Amazon DynamoDB table, and returns
        the most similar items sorted by similarity score based on the distance function configured for the index. Score
        interpretation depends on the distance function: COSINE - Returns the items with the k smallest scores. Scores
        range from 0 (identical) to 2 (opposite). Lower scores indicate higher similarity. EUCLIDEAN - Returns the items
        with the k smallest scores. Scores represent the Euclidean distance between vectors. Lower scores indicate
        higher similarity. DOT_PRODUCT - Returns the items with the k highest scores. Higher scores indicate higher
        similarity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.search_vectors(x_amz_target, request_options=request_options))

    async def start_bulk_put_items(
        self,
        x_amz_target: XAmzTargetStartBulkPutItemsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts an asynchronous bulk operation that reads items from Amazon S3 and writes them to an existing DynamoDB
        table, so you can efficiently load or migrate large datasets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentParameterMismatchException; LimitExceededException; ResourceInUseException;
                ResourceNotFoundException InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_bulk_put_items(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes the association of tags from an Amazon DynamoDB resource. You can call UntagResource up to five times
        per second, per account. UntagResource is an asynchronous operation. If you issue a ListTagsOfResource request
        immediately after an UntagResource request, DynamoDB might return your previous tag set, if there was one, or an
        empty tag set. This is because ListTagsOfResource uses an eventually consistent query, and the metadata for your
        tags or table might not be available at that moment. Wait for a few seconds, and then try the ListTagsOfResource
        request again. The application or removal of tags using TagResource and UntagResource APIs is eventually
        consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an overview on tagging
        DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def decrease_replication_factor2(
        self,
        x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecreaseReplicationFactor2ErrorBody]:
        """Removes one or more nodes from a DAX cluster. You cannot use DecreaseReplicationFactor to remove the last
        node in a DAX cluster. If you need to do this, use DeleteCluster instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DecreaseReplicationFactor"),
            headers=[
                param[XAmzTargetDecreaseReplicationFactorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=decrease_replication_factor2_error_mapper,
            request_options=request_options,
        )

    def describe_default_parameters(
        self,
        x_amz_target: XAmzTargetDescribeDefaultParametersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDefaultParametersErrorBody]:
        """Returns the default system parameter information for the DAX caching software.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeDefaultParameters"),
            headers=[
                param[XAmzTargetDescribeDefaultParametersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_default_parameters_error_mapper,
            request_options=request_options,
        )

    def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventsErrorBody]:
        """Returns events related to DAX clusters and parameter groups. You can obtain events specific to a particular
        DAX cluster or parameter group by providing the name as a parameter. By default, only the events occurring
        within the last 24 hours are returned; however, you can retrieve up to 14 days' worth of events if necessary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeEvents"),
            headers=[
                param[XAmzTargetDescribeEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_events_error_mapper,
            request_options=request_options,
        )

    def describe_parameters(
        self, x_amz_target: XAmzTargetDescribeParametersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeParametersErrorBody]:
        """Returns the detailed parameter list for a particular parameter group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeParameters"),
            headers=[
                param[XAmzTargetDescribeParametersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_parameters_error_mapper,
            request_options=request_options,
        )

    def describe_stream(
        self, x_amz_target: XAmzTargetDescribeStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeStreamErrorBody]:
        """Returns information about a stream, including the current status of the stream, its Amazon Resource Name
        (ARN), the composition of its shards, and its corresponding DynamoDB table. You can call DescribeStream at a
        maximum rate of 10 times per second. Each shard in the stream has a SequenceNumberRange associated with it. If
        the SequenceNumberRange has a StartingSequenceNumber but no EndingSequenceNumber, then the shard is still open
        (able to receive more stream records). If both StartingSequenceNumber and EndingSequenceNumber are present, then
        that shard is closed and can no longer receive more data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeStream"),
            headers=[
                param[XAmzTargetDescribeStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_stream_error_mapper,
            request_options=request_options,
        )

    def get_records(
        self, x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRecordsErrorBody]:
        """Retrieves the stream records from a given shard. Specify a shard iterator using the ShardIterator parameter.
        The shard iterator specifies the position in the shard from which you want to start reading stream records
        sequentially. If there are no stream records available in the portion of the shard that the iterator points to,
        GetRecords returns an empty list. Note that it might take multiple calls to get to a portion of the shard that
        contains stream records. GetRecords can retrieve a maximum of 1 MB of data or 1000 stream records, whichever
        comes first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#GetRecords"),
            headers=[
                param[XAmzTargetGetRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_records_error_mapper,
            request_options=request_options,
        )

    def get_shard_iterator(
        self, x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetShardIteratorErrorBody]:
        """Returns a shard iterator. A shard iterator provides information about how to retrieve the stream records from
        within a shard. Use the shard iterator in a subsequent GetRecords request to read the stream records from the
        shard. A shard iterator expires 15 minutes after it is returned to the requester.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#GetShardIterator"),
            headers=[
                param[XAmzTargetGetShardIteratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_shard_iterator_error_mapper,
            request_options=request_options,
        )

    def increase_replication_factor2(
        self,
        x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IncreaseReplicationFactor2ErrorBody]:
        """Adds one or more nodes to a DAX cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#IncreaseReplicationFactor"),
            headers=[
                param[XAmzTargetIncreaseReplicationFactorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=increase_replication_factor2_error_mapper,
            request_options=request_options,
        )

    def list_streams(
        self, x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStreamsErrorBody]:
        """Returns an array of stream ARNs associated with the current account and endpoint. If the TableName parameter
        is present, then ListStreams will return only the streams ARNs for that table. You can call ListStreams at a
        maximum rate of 5 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListStreams"),
            headers=[
                param[XAmzTargetListStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )

    def reboot_node2(
        self, x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RebootNode2ErrorBody]:
        """Reboots a single node of a DAX cluster. The reboot action takes place as soon as possible. During the reboot,
        the node status is set to REBOOTING. RebootNode restarts the DAX engine process and does not remove the contents
        of the cache.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#RebootNode"),
            headers=[
                param[XAmzTargetRebootNodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reboot_node2_error_mapper,
            request_options=request_options,
        )

    def search_vectors(
        self, x_amz_target: XAmzTargetSearchVectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SearchVectorsErrorBody]:
        """Performs a vector similarity search on a vector index associated with an Amazon DynamoDB table, and returns
        the most similar items sorted by similarity score based on the distance function configured for the index. Score
        interpretation depends on the distance function: COSINE - Returns the items with the k smallest scores. Scores
        range from 0 (identical) to 2 (opposite). Lower scores indicate higher similarity. EUCLIDEAN - Returns the items
        with the k smallest scores. Scores represent the Euclidean distance between vectors. Lower scores indicate
        higher similarity. DOT_PRODUCT - Returns the items with the k highest scores. Higher scores indicate higher
        similarity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SearchVectors"),
            headers=[
                param[XAmzTargetSearchVectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=search_vectors_error_mapper,
            request_options=request_options,
        )

    def start_bulk_put_items(
        self, x_amz_target: XAmzTargetStartBulkPutItemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartBulkPutItemsErrorBody]:
        """Starts an asynchronous bulk operation that reads items from Amazon S3 and writes them to an existing DynamoDB
        table, so you can efficiently load or migrate large datasets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartBulkPutItems"),
            headers=[
                param[XAmzTargetStartBulkPutItemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_bulk_put_items_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the association of tags from an Amazon DynamoDB resource. You can call UntagResource up to five times
        per second, per account. UntagResource is an asynchronous operation. If you issue a ListTagsOfResource request
        immediately after an UntagResource request, DynamoDB might return your previous tag set, if there was one, or an
        empty tag set. This is because ListTagsOfResource uses an eventually consistent query, and the metadata for your
        tags or table might not be available at that moment. Wait for a few seconds, and then try the ListTagsOfResource
        request again. The application or removal of tags using TagResource and UntagResource APIs is eventually
        consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an overview on tagging
        DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def decrease_replication_factor2(
        self,
        x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecreaseReplicationFactor2ErrorBody]:
        """Removes one or more nodes from a DAX cluster. You cannot use DecreaseReplicationFactor to remove the last
        node in a DAX cluster. If you need to do this, use DeleteCluster instead.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DecreaseReplicationFactor"),
            headers=[
                param[XAmzTargetDecreaseReplicationFactorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=decrease_replication_factor2_error_mapper,
            request_options=request_options,
        )

    async def describe_default_parameters(
        self,
        x_amz_target: XAmzTargetDescribeDefaultParametersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDefaultParametersErrorBody]:
        """Returns the default system parameter information for the DAX caching software.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeDefaultParameters"),
            headers=[
                param[XAmzTargetDescribeDefaultParametersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_default_parameters_error_mapper,
            request_options=request_options,
        )

    async def describe_events(
        self, x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEventsErrorBody]:
        """Returns events related to DAX clusters and parameter groups. You can obtain events specific to a particular
        DAX cluster or parameter group by providing the name as a parameter. By default, only the events occurring
        within the last 24 hours are returned; however, you can retrieve up to 14 days' worth of events if necessary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeEvents"),
            headers=[
                param[XAmzTargetDescribeEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_events_error_mapper,
            request_options=request_options,
        )

    async def describe_parameters(
        self,
        x_amz_target: XAmzTargetDescribeParametersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeParametersErrorBody]:
        """Returns the detailed parameter list for a particular parameter group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeParameters"),
            headers=[
                param[XAmzTargetDescribeParametersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_parameters_error_mapper,
            request_options=request_options,
        )

    async def describe_stream(
        self, x_amz_target: XAmzTargetDescribeStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeStreamErrorBody]:
        """Returns information about a stream, including the current status of the stream, its Amazon Resource Name
        (ARN), the composition of its shards, and its corresponding DynamoDB table. You can call DescribeStream at a
        maximum rate of 10 times per second. Each shard in the stream has a SequenceNumberRange associated with it. If
        the SequenceNumberRange has a StartingSequenceNumber but no EndingSequenceNumber, then the shard is still open
        (able to receive more stream records). If both StartingSequenceNumber and EndingSequenceNumber are present, then
        that shard is closed and can no longer receive more data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeStream"),
            headers=[
                param[XAmzTargetDescribeStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_stream_error_mapper,
            request_options=request_options,
        )

    async def get_records(
        self, x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRecordsErrorBody]:
        """Retrieves the stream records from a given shard. Specify a shard iterator using the ShardIterator parameter.
        The shard iterator specifies the position in the shard from which you want to start reading stream records
        sequentially. If there are no stream records available in the portion of the shard that the iterator points to,
        GetRecords returns an empty list. Note that it might take multiple calls to get to a portion of the shard that
        contains stream records. GetRecords can retrieve a maximum of 1 MB of data or 1000 stream records, whichever
        comes first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#GetRecords"),
            headers=[
                param[XAmzTargetGetRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_records_error_mapper,
            request_options=request_options,
        )

    async def get_shard_iterator(
        self, x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetShardIteratorErrorBody]:
        """Returns a shard iterator. A shard iterator provides information about how to retrieve the stream records from
        within a shard. Use the shard iterator in a subsequent GetRecords request to read the stream records from the
        shard. A shard iterator expires 15 minutes after it is returned to the requester.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#GetShardIterator"),
            headers=[
                param[XAmzTargetGetShardIteratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_shard_iterator_error_mapper,
            request_options=request_options,
        )

    async def increase_replication_factor2(
        self,
        x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IncreaseReplicationFactor2ErrorBody]:
        """Adds one or more nodes to a DAX cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#IncreaseReplicationFactor"),
            headers=[
                param[XAmzTargetIncreaseReplicationFactorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=increase_replication_factor2_error_mapper,
            request_options=request_options,
        )

    async def list_streams(
        self, x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStreamsErrorBody]:
        """Returns an array of stream ARNs associated with the current account and endpoint. If the TableName parameter
        is present, then ListStreams will return only the streams ARNs for that table. You can call ListStreams at a
        maximum rate of 5 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListStreams"),
            headers=[
                param[XAmzTargetListStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )

    async def reboot_node2(
        self, x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RebootNode2ErrorBody]:
        """Reboots a single node of a DAX cluster. The reboot action takes place as soon as possible. During the reboot,
        the node status is set to REBOOTING. RebootNode restarts the DAX engine process and does not remove the contents
        of the cache.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#RebootNode"),
            headers=[
                param[XAmzTargetRebootNodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reboot_node2_error_mapper,
            request_options=request_options,
        )

    async def search_vectors(
        self, x_amz_target: XAmzTargetSearchVectorsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SearchVectorsErrorBody]:
        """Performs a vector similarity search on a vector index associated with an Amazon DynamoDB table, and returns
        the most similar items sorted by similarity score based on the distance function configured for the index. Score
        interpretation depends on the distance function: COSINE - Returns the items with the k smallest scores. Scores
        range from 0 (identical) to 2 (opposite). Lower scores indicate higher similarity. EUCLIDEAN - Returns the items
        with the k smallest scores. Scores represent the Euclidean distance between vectors. Lower scores indicate
        higher similarity. DOT_PRODUCT - Returns the items with the k highest scores. Higher scores indicate higher
        similarity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SearchVectors"),
            headers=[
                param[XAmzTargetSearchVectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=search_vectors_error_mapper,
            request_options=request_options,
        )

    async def start_bulk_put_items(
        self,
        x_amz_target: XAmzTargetStartBulkPutItemsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartBulkPutItemsErrorBody]:
        """Starts an asynchronous bulk operation that reads items from Amazon S3 and writes them to an existing DynamoDB
        table, so you can efficiently load or migrate large datasets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartBulkPutItems"),
            headers=[
                param[XAmzTargetStartBulkPutItemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_bulk_put_items_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the association of tags from an Amazon DynamoDB resource. You can call UntagResource up to five times
        per second, per account. UntagResource is an asynchronous operation. If you issue a ListTagsOfResource request
        immediately after an UntagResource request, DynamoDB might return your previous tag set, if there was one, or an
        empty tag set. This is because ListTagsOfResource uses an eventually consistent query, and the metadata for your
        tags or table might not be available at that moment. Wait for a few seconds, and then try the ListTagsOfResource
        request again. The application or removal of tags using TagResource and UntagResource APIs is eventually
        consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an overview on tagging
        DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

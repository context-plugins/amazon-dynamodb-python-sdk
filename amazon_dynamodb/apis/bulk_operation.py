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
from ..errors.cancel_bulk_operation_error import CancelBulkOperationErrorBody, cancel_bulk_operation_error_mapper
from ..errors.decrease_replication_factor_error import (
    DecreaseReplicationFactorErrorBody,
    decrease_replication_factor_error_mapper,
)
from ..errors.describe_bulk_operation_error import DescribeBulkOperationErrorBody, describe_bulk_operation_error_mapper
from ..errors.increase_replication_factor_error import (
    IncreaseReplicationFactorErrorBody,
    increase_replication_factor_error_mapper,
)
from ..errors.list_bulk_operations_error import ListBulkOperationsErrorBody, list_bulk_operations_error_mapper
from ..errors.query_error import QueryErrorBody, query_error_mapper
from ..errors.reboot_node_error import RebootNodeErrorBody, reboot_node_error_mapper
from ..errors.scan_error import ScanErrorBody, scan_error_mapper
from ..errors.transact_get_items_error import TransactGetItemsErrorBody, transact_get_items_error_mapper
from ..errors.transact_write_items_error import TransactWriteItemsErrorBody, transact_write_items_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_bulk_operation_api import (
    XAmzTargetAmazonDynamoDbBulkOperationApiOrStr,
)
from ..models.enums.x_amz_target_decrease_replication_factor import XAmzTargetDecreaseReplicationFactorOrStr
from ..models.enums.x_amz_target_describe_bulk_operation import XAmzTargetDescribeBulkOperationOrStr
from ..models.enums.x_amz_target_increase_replication_factor import XAmzTargetIncreaseReplicationFactorOrStr
from ..models.enums.x_amz_target_list_bulk_operations import XAmzTargetListBulkOperationsOrStr
from ..models.enums.x_amz_target_query import XAmzTargetQueryOrStr
from ..models.enums.x_amz_target_reboot_node import XAmzTargetRebootNodeOrStr
from ..models.enums.x_amz_target_scan import XAmzTargetScanOrStr
from ..models.enums.x_amz_target_transact_get_items import XAmzTargetTransactGetItemsOrStr
from ..models.enums.x_amz_target_transact_write_items import XAmzTargetTransactWriteItemsOrStr
from ..server.server import Server


class BulkOperation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BulkOperationWithRawResponse(client, server, auth)

    def cancel_bulk_operation(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbBulkOperationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an in-progress bulk operation asynchronously. Cancellation doesn't remove items that the operation
        has already written. Use DescribeBulkOperation to monitor the operation until it reaches a terminal status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEndpointException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_bulk_operation(x_amz_target, request_options=request_options))

    def decrease_replication_factor(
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
            self._with_raw_response.decrease_replication_factor(x_amz_target, request_options=request_options)
        )

    def describe_bulk_operation(
        self, x_amz_target: XAmzTargetDescribeBulkOperationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified bulk operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEndpointException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_bulk_operation(x_amz_target, request_options=request_options))

    def increase_replication_factor(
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
            self._with_raw_response.increase_replication_factor(x_amz_target, request_options=request_options)
        )

    def list_bulk_operations(
        self, x_amz_target: XAmzTargetListBulkOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists bulk operations that started within the past 90 days for the current Amazon Web Services account and
        Amazon Web Services Region, with the most recent operations first. Results are paginated. Use the NextToken
        parameter to retrieve additional results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_bulk_operations(x_amz_target, request_options=request_options))

    def query(self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """You must provide the name of the partition key attribute and a single value for that attribute. Query returns
        all items with that partition key value. Optionally, you can provide a sort key attribute and use a comparison
        operator to refine the search results. Use the KeyConditionExpression parameter to provide a specific value for
        the partition key. The Query operation will return all of the items from the table or index with that partition
        key value. You can optionally narrow the scope of the Query operation by specifying a sort key value and a
        comparison operator in KeyConditionExpression. To further refine the Query results, you can optionally provide a
        FilterExpression. A FilterExpression determines which items within the results should be returned to you. All of
        the other results are discarded. A Query operation always returns a result set. If no matching items are found,
        the result set will be empty. Queries that do not return results consume the minimum number of read capacity
        units for that type of read operation. DynamoDB calculates the number of read capacity units consumed based on
        item size, not on the amount of data that is returned to an application. The number of cap

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.query(x_amz_target, request_options=request_options))

    def reboot_node(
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
        return unwrap(self._with_raw_response.reboot_node(x_amz_target, request_options=request_options))

    def scan(self, x_amz_target: XAmzTargetScanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """The Scan operation returns one or more items and item attributes by accessing every item in a table or a
        secondary index. To have DynamoDB return fewer items, you can provide a FilterExpression operation. If the total
        size of scanned items exceeds the maximum dataset size limit of 1 MB, the scan completes and results are
        returned to the user. The LastEvaluatedKey value is also returned and the requestor can use the LastEvaluatedKey
        to continue the scan in a subsequent operation. Each scan response also includes number of items that were
        scanned (ScannedCount) as part of the request. If using a FilterExpression, a scan result can result in no items
        meeting the criteria and the Count will result in zero. If you did not use a FilterExpression in the scan
        request, then Count is the same as ScannedCount. Count and ScannedCount only return the count of items specific
        to a single scan request and, unless the table is less than 1MB, do not represent the total number of items in
        the table. A single Scan operation first reads up to the maximum number of items set (if using the Limit
        parameter) or a maximum of 1 MB of data and then applies any filtering to the results if a FilterExpression is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.scan(x_amz_target, request_options=request_options))

    def transact_get_items(
        self, x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """TransactGetItems is a synchronous operation that atomically retrieves multiple items from one or more tables
        (but not from indexes) in a single account and Region. A TransactGetItems call can contain up to 100
        TransactGetItem objects, each of which contains a Get structure that specifies an item to retrieve from a table
        in the account and Region. A call to TransactGetItems cannot retrieve items from tables in more than one Amazon
        Web Services account or Region. The aggregate size of the items in the transaction cannot exceed 4 MB. DynamoDB
        rejects the entire TransactGetItems request if any of the following is true: A conflicting operation is in the
        process of updating an item to be read. There is insufficient provisioned capacity for the transaction to be
        completed. There is a user error, such as an invalid data format. The aggregate size of the items in the
        transaction exceeded 4 MB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException; TransactionCanceledException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.transact_get_items(x_amz_target, request_options=request_options))

    def transact_write_items(
        self, x_amz_target: XAmzTargetTransactWriteItemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """TransactWriteItems is a synchronous write operation that groups up to 100 action requests. These actions can
        target items in different tables, but not in different Amazon Web Services accounts or Regions, and no two
        actions can target the same item. For example, you cannot both ConditionCheck and Update the same item. The
        aggregate size of the items in the transaction cannot exceed 4 MB. The actions are completed atomically so that
        either all of them succeed, or all of them fail. They are defined by the following objects: Put — Initiates a
        PutItem operation to write a new item. This structure specifies the primary key of the item to be written, the
        name of the table to write it in, an optional condition expression that must be satisfied for the write to
        succeed, a list of the item's attributes, and a field indicating whether to retrieve the item's attributes if
        the condition is not met. Update — Initiates an UpdateItem operation to update an existing item. This structure
        specifies the primary key of the item to be updated, the name of the table where it resides, an optional
        condition expression that must be satisfied for the update to succeed, an expression that defines one or more

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentParameterMismatchException; ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException; TransactionCanceledException;
                TransactionInProgressException InternalServerError InvalidEndpointException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.transact_write_items(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BulkOperationWithRawResponse:
        return self._with_raw_response


class AsyncBulkOperation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBulkOperationWithRawResponse(client, server, auth)

    async def cancel_bulk_operation(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbBulkOperationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an in-progress bulk operation asynchronously. Cancellation doesn't remove items that the operation
        has already written. Use DescribeBulkOperation to monitor the operation until it reaches a terminal status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEndpointException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_bulk_operation(x_amz_target, request_options=request_options)
        )

    async def decrease_replication_factor(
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
            await self._with_raw_response.decrease_replication_factor(x_amz_target, request_options=request_options)
        )

    async def describe_bulk_operation(
        self,
        x_amz_target: XAmzTargetDescribeBulkOperationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified bulk operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEndpointException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_bulk_operation(x_amz_target, request_options=request_options)
        )

    async def increase_replication_factor(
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
            await self._with_raw_response.increase_replication_factor(x_amz_target, request_options=request_options)
        )

    async def list_bulk_operations(
        self,
        x_amz_target: XAmzTargetListBulkOperationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists bulk operations that started within the past 90 days for the current Amazon Web Services account and
        Amazon Web Services Region, with the most recent operations first. Results are paginated. Use the NextToken
        parameter to retrieve additional results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_bulk_operations(x_amz_target, request_options=request_options))

    async def query(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """You must provide the name of the partition key attribute and a single value for that attribute. Query returns
        all items with that partition key value. Optionally, you can provide a sort key attribute and use a comparison
        operator to refine the search results. Use the KeyConditionExpression parameter to provide a specific value for
        the partition key. The Query operation will return all of the items from the table or index with that partition
        key value. You can optionally narrow the scope of the Query operation by specifying a sort key value and a
        comparison operator in KeyConditionExpression. To further refine the Query results, you can optionally provide a
        FilterExpression. A FilterExpression determines which items within the results should be returned to you. All of
        the other results are discarded. A Query operation always returns a result set. If no matching items are found,
        the result set will be empty. Queries that do not return results consume the minimum number of read capacity
        units for that type of read operation. DynamoDB calculates the number of read capacity units consumed based on
        item size, not on the amount of data that is returned to an application. The number of cap

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.query(x_amz_target, request_options=request_options))

    async def reboot_node(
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
        return unwrap(await self._with_raw_response.reboot_node(x_amz_target, request_options=request_options))

    async def scan(
        self, x_amz_target: XAmzTargetScanOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The Scan operation returns one or more items and item attributes by accessing every item in a table or a
        secondary index. To have DynamoDB return fewer items, you can provide a FilterExpression operation. If the total
        size of scanned items exceeds the maximum dataset size limit of 1 MB, the scan completes and results are
        returned to the user. The LastEvaluatedKey value is also returned and the requestor can use the LastEvaluatedKey
        to continue the scan in a subsequent operation. Each scan response also includes number of items that were
        scanned (ScannedCount) as part of the request. If using a FilterExpression, a scan result can result in no items
        meeting the criteria and the Count will result in zero. If you did not use a FilterExpression in the scan
        request, then Count is the same as ScannedCount. Count and ScannedCount only return the count of items specific
        to a single scan request and, unless the table is less than 1MB, do not represent the total number of items in
        the table. A single Scan operation first reads up to the maximum number of items set (if using the Limit
        parameter) or a maximum of 1 MB of data and then applies any filtering to the results if a FilterExpression is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.scan(x_amz_target, request_options=request_options))

    async def transact_get_items(
        self, x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """TransactGetItems is a synchronous operation that atomically retrieves multiple items from one or more tables
        (but not from indexes) in a single account and Region. A TransactGetItems call can contain up to 100
        TransactGetItem objects, each of which contains a Get structure that specifies an item to retrieve from a table
        in the account and Region. A call to TransactGetItems cannot retrieve items from tables in more than one Amazon
        Web Services account or Region. The aggregate size of the items in the transaction cannot exceed 4 MB. DynamoDB
        rejects the entire TransactGetItems request if any of the following is true: A conflicting operation is in the
        process of updating an item to be read. There is insufficient provisioned capacity for the transaction to be
        completed. There is a user error, such as an invalid data format. The aggregate size of the items in the
        transaction exceeded 4 MB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException; TransactionCanceledException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.transact_get_items(x_amz_target, request_options=request_options))

    async def transact_write_items(
        self,
        x_amz_target: XAmzTargetTransactWriteItemsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """TransactWriteItems is a synchronous write operation that groups up to 100 action requests. These actions can
        target items in different tables, but not in different Amazon Web Services accounts or Regions, and no two
        actions can target the same item. For example, you cannot both ConditionCheck and Update the same item. The
        aggregate size of the items in the transaction cannot exceed 4 MB. The actions are completed atomically so that
        either all of them succeed, or all of them fail. They are defined by the following objects: Put — Initiates a
        PutItem operation to write a new item. This structure specifies the primary key of the item to be written, the
        name of the table to write it in, an optional condition expression that must be satisfied for the write to
        succeed, a list of the item's attributes, and a field indicating whether to retrieve the item's attributes if
        the condition is not met. Update — Initiates an UpdateItem operation to update an existing item. This structure
        specifies the primary key of the item to be updated, the name of the table where it resides, an optional
        condition expression that must be satisfied for the update to succeed, an expression that defines one or more

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentParameterMismatchException; ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException; TransactionCanceledException;
                TransactionInProgressException InternalServerError InvalidEndpointException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.transact_write_items(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBulkOperationWithRawResponse:
        return self._with_raw_response


class BulkOperationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_bulk_operation(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbBulkOperationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelBulkOperationErrorBody]:
        """Cancels an in-progress bulk operation asynchronously. Cancellation doesn't remove items that the operation
        has already written. Use DescribeBulkOperation to monitor the operation until it reaches a terminal status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelBulkOperation"),
            headers=[
                param[XAmzTargetAmazonDynamoDbBulkOperationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_bulk_operation_error_mapper,
            request_options=request_options,
        )

    def decrease_replication_factor(
        self,
        x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecreaseReplicationFactorErrorBody]:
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
            error_mapper=decrease_replication_factor_error_mapper,
            request_options=request_options,
        )

    def describe_bulk_operation(
        self, x_amz_target: XAmzTargetDescribeBulkOperationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBulkOperationErrorBody]:
        """Describes the specified bulk operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeBulkOperation"),
            headers=[
                param[XAmzTargetDescribeBulkOperationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_bulk_operation_error_mapper,
            request_options=request_options,
        )

    def increase_replication_factor(
        self,
        x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IncreaseReplicationFactorErrorBody]:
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
            error_mapper=increase_replication_factor_error_mapper,
            request_options=request_options,
        )

    def list_bulk_operations(
        self, x_amz_target: XAmzTargetListBulkOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBulkOperationsErrorBody]:
        """Lists bulk operations that started within the past 90 days for the current Amazon Web Services account and
        Amazon Web Services Region, with the most recent operations first. Results are paginated. Use the NextToken
        parameter to retrieve additional results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListBulkOperations"),
            headers=[
                param[XAmzTargetListBulkOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bulk_operations_error_mapper,
            request_options=request_options,
        )

    def query(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, QueryErrorBody]:
        """You must provide the name of the partition key attribute and a single value for that attribute. Query returns
        all items with that partition key value. Optionally, you can provide a sort key attribute and use a comparison
        operator to refine the search results. Use the KeyConditionExpression parameter to provide a specific value for
        the partition key. The Query operation will return all of the items from the table or index with that partition
        key value. You can optionally narrow the scope of the Query operation by specifying a sort key value and a
        comparison operator in KeyConditionExpression. To further refine the Query results, you can optionally provide a
        FilterExpression. A FilterExpression determines which items within the results should be returned to you. All of
        the other results are discarded. A Query operation always returns a result set. If no matching items are found,
        the result set will be empty. Queries that do not return results consume the minimum number of read capacity
        units for that type of read operation. DynamoDB calculates the number of read capacity units consumed based on
        item size, not on the amount of data that is returned to an application. The number of cap

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Query"),
            headers=[
                param[XAmzTargetQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=query_error_mapper,
            request_options=request_options,
        )

    def reboot_node(
        self, x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RebootNodeErrorBody]:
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
            error_mapper=reboot_node_error_mapper,
            request_options=request_options,
        )

    def scan(
        self, x_amz_target: XAmzTargetScanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ScanErrorBody]:
        """The Scan operation returns one or more items and item attributes by accessing every item in a table or a
        secondary index. To have DynamoDB return fewer items, you can provide a FilterExpression operation. If the total
        size of scanned items exceeds the maximum dataset size limit of 1 MB, the scan completes and results are
        returned to the user. The LastEvaluatedKey value is also returned and the requestor can use the LastEvaluatedKey
        to continue the scan in a subsequent operation. Each scan response also includes number of items that were
        scanned (ScannedCount) as part of the request. If using a FilterExpression, a scan result can result in no items
        meeting the criteria and the Count will result in zero. If you did not use a FilterExpression in the scan
        request, then Count is the same as ScannedCount. Count and ScannedCount only return the count of items specific
        to a single scan request and, unless the table is less than 1MB, do not represent the total number of items in
        the table. A single Scan operation first reads up to the maximum number of items set (if using the Limit
        parameter) or a maximum of 1 MB of data and then applies any filtering to the results if a FilterExpression is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Scan"),
            headers=[param[XAmzTargetScanOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=scan_error_mapper,
            request_options=request_options,
        )

    def transact_get_items(
        self, x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TransactGetItemsErrorBody]:
        """TransactGetItems is a synchronous operation that atomically retrieves multiple items from one or more tables
        (but not from indexes) in a single account and Region. A TransactGetItems call can contain up to 100
        TransactGetItem objects, each of which contains a Get structure that specifies an item to retrieve from a table
        in the account and Region. A call to TransactGetItems cannot retrieve items from tables in more than one Amazon
        Web Services account or Region. The aggregate size of the items in the transaction cannot exceed 4 MB. DynamoDB
        rejects the entire TransactGetItems request if any of the following is true: A conflicting operation is in the
        process of updating an item to be read. There is insufficient provisioned capacity for the transaction to be
        completed. There is a user error, such as an invalid data format. The aggregate size of the items in the
        transaction exceeded 4 MB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TransactGetItems"),
            headers=[
                param[XAmzTargetTransactGetItemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=transact_get_items_error_mapper,
            request_options=request_options,
        )

    def transact_write_items(
        self, x_amz_target: XAmzTargetTransactWriteItemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TransactWriteItemsErrorBody]:
        """TransactWriteItems is a synchronous write operation that groups up to 100 action requests. These actions can
        target items in different tables, but not in different Amazon Web Services accounts or Regions, and no two
        actions can target the same item. For example, you cannot both ConditionCheck and Update the same item. The
        aggregate size of the items in the transaction cannot exceed 4 MB. The actions are completed atomically so that
        either all of them succeed, or all of them fail. They are defined by the following objects: Put — Initiates a
        PutItem operation to write a new item. This structure specifies the primary key of the item to be written, the
        name of the table to write it in, an optional condition expression that must be satisfied for the write to
        succeed, a list of the item's attributes, and a field indicating whether to retrieve the item's attributes if
        the condition is not met. Update — Initiates an UpdateItem operation to update an existing item. This structure
        specifies the primary key of the item to be updated, the name of the table where it resides, an optional
        condition expression that must be satisfied for the update to succeed, an expression that defines one or more

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TransactWriteItems"),
            headers=[
                param[XAmzTargetTransactWriteItemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=transact_write_items_error_mapper,
            request_options=request_options,
        )


class AsyncBulkOperationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_bulk_operation(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbBulkOperationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelBulkOperationErrorBody]:
        """Cancels an in-progress bulk operation asynchronously. Cancellation doesn't remove items that the operation
        has already written. Use DescribeBulkOperation to monitor the operation until it reaches a terminal status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelBulkOperation"),
            headers=[
                param[XAmzTargetAmazonDynamoDbBulkOperationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_bulk_operation_error_mapper,
            request_options=request_options,
        )

    async def decrease_replication_factor(
        self,
        x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecreaseReplicationFactorErrorBody]:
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
            error_mapper=decrease_replication_factor_error_mapper,
            request_options=request_options,
        )

    async def describe_bulk_operation(
        self,
        x_amz_target: XAmzTargetDescribeBulkOperationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBulkOperationErrorBody]:
        """Describes the specified bulk operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeBulkOperation"),
            headers=[
                param[XAmzTargetDescribeBulkOperationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_bulk_operation_error_mapper,
            request_options=request_options,
        )

    async def increase_replication_factor(
        self,
        x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IncreaseReplicationFactorErrorBody]:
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
            error_mapper=increase_replication_factor_error_mapper,
            request_options=request_options,
        )

    async def list_bulk_operations(
        self,
        x_amz_target: XAmzTargetListBulkOperationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBulkOperationsErrorBody]:
        """Lists bulk operations that started within the past 90 days for the current Amazon Web Services account and
        Amazon Web Services Region, with the most recent operations first. Results are paginated. Use the NextToken
        parameter to retrieve additional results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListBulkOperations"),
            headers=[
                param[XAmzTargetListBulkOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bulk_operations_error_mapper,
            request_options=request_options,
        )

    async def query(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, QueryErrorBody]:
        """You must provide the name of the partition key attribute and a single value for that attribute. Query returns
        all items with that partition key value. Optionally, you can provide a sort key attribute and use a comparison
        operator to refine the search results. Use the KeyConditionExpression parameter to provide a specific value for
        the partition key. The Query operation will return all of the items from the table or index with that partition
        key value. You can optionally narrow the scope of the Query operation by specifying a sort key value and a
        comparison operator in KeyConditionExpression. To further refine the Query results, you can optionally provide a
        FilterExpression. A FilterExpression determines which items within the results should be returned to you. All of
        the other results are discarded. A Query operation always returns a result set. If no matching items are found,
        the result set will be empty. Queries that do not return results consume the minimum number of read capacity
        units for that type of read operation. DynamoDB calculates the number of read capacity units consumed based on
        item size, not on the amount of data that is returned to an application. The number of cap

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Query"),
            headers=[
                param[XAmzTargetQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=query_error_mapper,
            request_options=request_options,
        )

    async def reboot_node(
        self, x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RebootNodeErrorBody]:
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
            error_mapper=reboot_node_error_mapper,
            request_options=request_options,
        )

    async def scan(
        self, x_amz_target: XAmzTargetScanOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ScanErrorBody]:
        """The Scan operation returns one or more items and item attributes by accessing every item in a table or a
        secondary index. To have DynamoDB return fewer items, you can provide a FilterExpression operation. If the total
        size of scanned items exceeds the maximum dataset size limit of 1 MB, the scan completes and results are
        returned to the user. The LastEvaluatedKey value is also returned and the requestor can use the LastEvaluatedKey
        to continue the scan in a subsequent operation. Each scan response also includes number of items that were
        scanned (ScannedCount) as part of the request. If using a FilterExpression, a scan result can result in no items
        meeting the criteria and the Count will result in zero. If you did not use a FilterExpression in the scan
        request, then Count is the same as ScannedCount. Count and ScannedCount only return the count of items specific
        to a single scan request and, unless the table is less than 1MB, do not represent the total number of items in
        the table. A single Scan operation first reads up to the maximum number of items set (if using the Limit
        parameter) or a maximum of 1 MB of data and then applies any filtering to the results if a FilterExpression is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Scan"),
            headers=[param[XAmzTargetScanOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=scan_error_mapper,
            request_options=request_options,
        )

    async def transact_get_items(
        self, x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TransactGetItemsErrorBody]:
        """TransactGetItems is a synchronous operation that atomically retrieves multiple items from one or more tables
        (but not from indexes) in a single account and Region. A TransactGetItems call can contain up to 100
        TransactGetItem objects, each of which contains a Get structure that specifies an item to retrieve from a table
        in the account and Region. A call to TransactGetItems cannot retrieve items from tables in more than one Amazon
        Web Services account or Region. The aggregate size of the items in the transaction cannot exceed 4 MB. DynamoDB
        rejects the entire TransactGetItems request if any of the following is true: A conflicting operation is in the
        process of updating an item to be read. There is insufficient provisioned capacity for the transaction to be
        completed. There is a user error, such as an invalid data format. The aggregate size of the items in the
        transaction exceeded 4 MB.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TransactGetItems"),
            headers=[
                param[XAmzTargetTransactGetItemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=transact_get_items_error_mapper,
            request_options=request_options,
        )

    async def transact_write_items(
        self,
        x_amz_target: XAmzTargetTransactWriteItemsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TransactWriteItemsErrorBody]:
        """TransactWriteItems is a synchronous write operation that groups up to 100 action requests. These actions can
        target items in different tables, but not in different Amazon Web Services accounts or Regions, and no two
        actions can target the same item. For example, you cannot both ConditionCheck and Update the same item. The
        aggregate size of the items in the transaction cannot exceed 4 MB. The actions are completed atomically so that
        either all of them succeed, or all of them fail. They are defined by the following objects: Put — Initiates a
        PutItem operation to write a new item. This structure specifies the primary key of the item to be written, the
        name of the table to write it in, an optional condition expression that must be satisfied for the write to
        succeed, a list of the item's attributes, and a field indicating whether to retrieve the item's attributes if
        the condition is not met. Update — Initiates an UpdateItem operation to update an existing item. This structure
        specifies the primary key of the item to be updated, the name of the table where it resides, an optional
        condition expression that must be satisfied for the update to succeed, an expression that defines one or more

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TransactWriteItems"),
            headers=[
                param[XAmzTargetTransactWriteItemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=transact_write_items_error_mapper,
            request_options=request_options,
        )

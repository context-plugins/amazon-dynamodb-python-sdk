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
from ..errors.batch_execute_statement_error import BatchExecuteStatementErrorBody, batch_execute_statement_error_mapper
from ..errors.batch_get_item_error import BatchGetItemErrorBody, batch_get_item_error_mapper
from ..errors.batch_write_item_error import BatchWriteItemErrorBody, batch_write_item_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_batch_api import XAmzTargetAmazonDynamoDbBatchApiOrStr
from ..models.enums.x_amz_target_batch_get_item import XAmzTargetBatchGetItemOrStr
from ..models.enums.x_amz_target_batch_write_item import XAmzTargetBatchWriteItemOrStr
from ..server.server import Server


class Batch:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BatchWithRawResponse(client, server, auth)

    def batch_execute_statement(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbBatchApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This operation allows you to perform batch reads or writes on data stored in DynamoDB, using PartiQL. Each
        read statement in a BatchExecuteStatement must specify an equality condition on all key attributes. This
        enforces that each SELECT statement in a batch returns at most a single item. For more information, see Running
        batch operations with PartiQL for DynamoDB . The entire batch must consist of either read statements or write
        statements, you cannot mix both in one batch. A HTTP 200 response does not mean that all statements in the
        BatchExecuteStatement succeeded. Error details for individual statements can be found under the Error field of
        the BatchStatementResponse for each statement.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError RequestLimitExceeded; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_execute_statement(x_amz_target, request_options=request_options))

    def batch_get_item(
        self, x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The BatchGetItem operation returns the attributes of one or more items from one or more tables. You identify
        requested items by primary key. A single operation can retrieve up to 16 MB of data, which can contain as many
        as 100 items. BatchGetItem returns a partial result if the response size limit is exceeded, the table's
        provisioned throughput is exceeded, more than 1MB per partition is requested, or an internal processing failure
        occurs. If a partial result is returned, the operation returns a value for UnprocessedKeys. You can use this
        value to retry the operation starting with the next item to get. If you request more than 100 items,
        BatchGetItem returns a ValidationException with the message "Too many items requested for the BatchGetItem
        call." For example, if you ask to retrieve 100 items, but each individual item is 300 KB in size, the system
        returns 52 items (so as not to exceed the 16 MB limit). It also returns an appropriate UnprocessedKeys value so
        you can get the next page of results. If desired, your application can include its own logic to assemble the
        pages of results into one dataset. If none of the items can be processed due to insufficient provisioned
        throughput o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_item(x_amz_target, request_options=request_options))

    def batch_write_item(
        self, x_amz_target: XAmzTargetBatchWriteItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The BatchWriteItem operation puts or deletes multiple items in one or more tables. A single call to
        BatchWriteItem can transmit up to 16MB of data over the network, consisting of up to 25 item put or delete
        operations. While individual items can be up to 400 KB once stored, it's important to note that an item's
        representation might be greater than 400KB while being sent in DynamoDB's JSON format for the API call. For more
        details on this distinction, see Naming Rules and Data Types. BatchWriteItem cannot update items. If you perform
        a BatchWriteItem operation on an existing item, that item's values will be overwritten by the operation and it
        will appear like it was updated. To update items, we recommend you use the UpdateItem action. The individual
        PutItem and DeleteItem operations specified in BatchWriteItem are atomic; however BatchWriteItem as a whole is
        not. If any requested operations fail because the table's provisioned throughput is exceeded or an internal
        processing failure occurs, the failed operations are returned in the UnprocessedItems response parameter. You
        can investigate and optionally resend the requests. Typically, you would call BatchWriteItem in a loop. Each ite

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; ReplicatedWriteConflictException; RequestLimitExceeded;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_write_item(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BatchWithRawResponse:
        return self._with_raw_response


class AsyncBatch:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBatchWithRawResponse(client, server, auth)

    async def batch_execute_statement(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbBatchApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation allows you to perform batch reads or writes on data stored in DynamoDB, using PartiQL. Each
        read statement in a BatchExecuteStatement must specify an equality condition on all key attributes. This
        enforces that each SELECT statement in a batch returns at most a single item. For more information, see Running
        batch operations with PartiQL for DynamoDB . The entire batch must consist of either read statements or write
        statements, you cannot mix both in one batch. A HTTP 200 response does not mean that all statements in the
        BatchExecuteStatement succeeded. Error details for individual statements can be found under the Error field of
        the BatchStatementResponse for each statement.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError RequestLimitExceeded; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_execute_statement(x_amz_target, request_options=request_options)
        )

    async def batch_get_item(
        self, x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The BatchGetItem operation returns the attributes of one or more items from one or more tables. You identify
        requested items by primary key. A single operation can retrieve up to 16 MB of data, which can contain as many
        as 100 items. BatchGetItem returns a partial result if the response size limit is exceeded, the table's
        provisioned throughput is exceeded, more than 1MB per partition is requested, or an internal processing failure
        occurs. If a partial result is returned, the operation returns a value for UnprocessedKeys. You can use this
        value to retry the operation starting with the next item to get. If you request more than 100 items,
        BatchGetItem returns a ValidationException with the message "Too many items requested for the BatchGetItem
        call." For example, if you ask to retrieve 100 items, but each individual item is 300 KB in size, the system
        returns 52 items (so as not to exceed the 16 MB limit). It also returns an appropriate UnprocessedKeys value so
        you can get the next page of results. If desired, your application can include its own logic to assemble the
        pages of results into one dataset. If none of the items can be processed due to insufficient provisioned
        throughput o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_get_item(x_amz_target, request_options=request_options))

    async def batch_write_item(
        self, x_amz_target: XAmzTargetBatchWriteItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The BatchWriteItem operation puts or deletes multiple items in one or more tables. A single call to
        BatchWriteItem can transmit up to 16MB of data over the network, consisting of up to 25 item put or delete
        operations. While individual items can be up to 400 KB once stored, it's important to note that an item's
        representation might be greater than 400KB while being sent in DynamoDB's JSON format for the API call. For more
        details on this distinction, see Naming Rules and Data Types. BatchWriteItem cannot update items. If you perform
        a BatchWriteItem operation on an existing item, that item's values will be overwritten by the operation and it
        will appear like it was updated. To update items, we recommend you use the UpdateItem action. The individual
        PutItem and DeleteItem operations specified in BatchWriteItem are atomic; however BatchWriteItem as a whole is
        not. If any requested operations fail because the table's provisioned throughput is exceeded or an internal
        processing failure occurs, the failed operations are returned in the UnprocessedItems response parameter. You
        can investigate and optionally resend the requests. Typically, you would call BatchWriteItem in a loop. Each ite

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; ReplicatedWriteConflictException; RequestLimitExceeded;
                ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_write_item(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBatchWithRawResponse:
        return self._with_raw_response


class BatchWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_execute_statement(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbBatchApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchExecuteStatementErrorBody]:
        """This operation allows you to perform batch reads or writes on data stored in DynamoDB, using PartiQL. Each
        read statement in a BatchExecuteStatement must specify an equality condition on all key attributes. This
        enforces that each SELECT statement in a batch returns at most a single item. For more information, see Running
        batch operations with PartiQL for DynamoDB . The entire batch must consist of either read statements or write
        statements, you cannot mix both in one batch. A HTTP 200 response does not mean that all statements in the
        BatchExecuteStatement succeeded. Error details for individual statements can be found under the Error field of
        the BatchStatementResponse for each statement.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchExecuteStatement"),
            headers=[
                param[XAmzTargetAmazonDynamoDbBatchApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_execute_statement_error_mapper,
            request_options=request_options,
        )

    def batch_get_item(
        self, x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetItemErrorBody]:
        """The BatchGetItem operation returns the attributes of one or more items from one or more tables. You identify
        requested items by primary key. A single operation can retrieve up to 16 MB of data, which can contain as many
        as 100 items. BatchGetItem returns a partial result if the response size limit is exceeded, the table's
        provisioned throughput is exceeded, more than 1MB per partition is requested, or an internal processing failure
        occurs. If a partial result is returned, the operation returns a value for UnprocessedKeys. You can use this
        value to retry the operation starting with the next item to get. If you request more than 100 items,
        BatchGetItem returns a ValidationException with the message "Too many items requested for the BatchGetItem
        call." For example, if you ask to retrieve 100 items, but each individual item is 300 KB in size, the system
        returns 52 items (so as not to exceed the 16 MB limit). It also returns an appropriate UnprocessedKeys value so
        you can get the next page of results. If desired, your application can include its own logic to assemble the
        pages of results into one dataset. If none of the items can be processed due to insufficient provisioned
        throughput o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetItem"),
            headers=[
                param[XAmzTargetBatchGetItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_item_error_mapper,
            request_options=request_options,
        )

    def batch_write_item(
        self, x_amz_target: XAmzTargetBatchWriteItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchWriteItemErrorBody]:
        """The BatchWriteItem operation puts or deletes multiple items in one or more tables. A single call to
        BatchWriteItem can transmit up to 16MB of data over the network, consisting of up to 25 item put or delete
        operations. While individual items can be up to 400 KB once stored, it's important to note that an item's
        representation might be greater than 400KB while being sent in DynamoDB's JSON format for the API call. For more
        details on this distinction, see Naming Rules and Data Types. BatchWriteItem cannot update items. If you perform
        a BatchWriteItem operation on an existing item, that item's values will be overwritten by the operation and it
        will appear like it was updated. To update items, we recommend you use the UpdateItem action. The individual
        PutItem and DeleteItem operations specified in BatchWriteItem are atomic; however BatchWriteItem as a whole is
        not. If any requested operations fail because the table's provisioned throughput is exceeded or an internal
        processing failure occurs, the failed operations are returned in the UnprocessedItems response parameter. You
        can investigate and optionally resend the requests. Typically, you would call BatchWriteItem in a loop. Each ite

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchWriteItem"),
            headers=[
                param[XAmzTargetBatchWriteItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_write_item_error_mapper,
            request_options=request_options,
        )


class AsyncBatchWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_execute_statement(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbBatchApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchExecuteStatementErrorBody]:
        """This operation allows you to perform batch reads or writes on data stored in DynamoDB, using PartiQL. Each
        read statement in a BatchExecuteStatement must specify an equality condition on all key attributes. This
        enforces that each SELECT statement in a batch returns at most a single item. For more information, see Running
        batch operations with PartiQL for DynamoDB . The entire batch must consist of either read statements or write
        statements, you cannot mix both in one batch. A HTTP 200 response does not mean that all statements in the
        BatchExecuteStatement succeeded. Error details for individual statements can be found under the Error field of
        the BatchStatementResponse for each statement.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchExecuteStatement"),
            headers=[
                param[XAmzTargetAmazonDynamoDbBatchApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_execute_statement_error_mapper,
            request_options=request_options,
        )

    async def batch_get_item(
        self, x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetItemErrorBody]:
        """The BatchGetItem operation returns the attributes of one or more items from one or more tables. You identify
        requested items by primary key. A single operation can retrieve up to 16 MB of data, which can contain as many
        as 100 items. BatchGetItem returns a partial result if the response size limit is exceeded, the table's
        provisioned throughput is exceeded, more than 1MB per partition is requested, or an internal processing failure
        occurs. If a partial result is returned, the operation returns a value for UnprocessedKeys. You can use this
        value to retry the operation starting with the next item to get. If you request more than 100 items,
        BatchGetItem returns a ValidationException with the message "Too many items requested for the BatchGetItem
        call." For example, if you ask to retrieve 100 items, but each individual item is 300 KB in size, the system
        returns 52 items (so as not to exceed the 16 MB limit). It also returns an appropriate UnprocessedKeys value so
        you can get the next page of results. If desired, your application can include its own logic to assemble the
        pages of results into one dataset. If none of the items can be processed due to insufficient provisioned
        throughput o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetItem"),
            headers=[
                param[XAmzTargetBatchGetItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_item_error_mapper,
            request_options=request_options,
        )

    async def batch_write_item(
        self, x_amz_target: XAmzTargetBatchWriteItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchWriteItemErrorBody]:
        """The BatchWriteItem operation puts or deletes multiple items in one or more tables. A single call to
        BatchWriteItem can transmit up to 16MB of data over the network, consisting of up to 25 item put or delete
        operations. While individual items can be up to 400 KB once stored, it's important to note that an item's
        representation might be greater than 400KB while being sent in DynamoDB's JSON format for the API call. For more
        details on this distinction, see Naming Rules and Data Types. BatchWriteItem cannot update items. If you perform
        a BatchWriteItem operation on an existing item, that item's values will be overwritten by the operation and it
        will appear like it was updated. To update items, we recommend you use the UpdateItem action. The individual
        PutItem and DeleteItem operations specified in BatchWriteItem are atomic; however BatchWriteItem as a whole is
        not. If any requested operations fail because the table's provisioned throughput is exceeded or an internal
        processing failure occurs, the failed operations are returned in the UnprocessedItems response parameter. You
        can investigate and optionally resend the requests. Typically, you would call BatchWriteItem in a loop. Each ite

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchWriteItem"),
            headers=[
                param[XAmzTargetBatchWriteItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_write_item_error_mapper,
            request_options=request_options,
        )

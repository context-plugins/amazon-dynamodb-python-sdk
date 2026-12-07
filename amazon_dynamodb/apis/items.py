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
from ..errors.batch_get_item2_error import BatchGetItem2ErrorBody, batch_get_item2_error_mapper
from ..errors.delete_item_error import DeleteItemErrorBody, delete_item_error_mapper
from ..errors.get_item_error import GetItemErrorBody, get_item_error_mapper
from ..errors.put_item_error import PutItemErrorBody, put_item_error_mapper
from ..errors.update_item_error import UpdateItemErrorBody, update_item_error_mapper
from ..models.enums.x_amz_target_batch_get_item import XAmzTargetBatchGetItemOrStr
from ..models.enums.x_amz_target_delete_item import XAmzTargetDeleteItemOrStr
from ..models.enums.x_amz_target_get_item import XAmzTargetGetItemOrStr
from ..models.enums.x_amz_target_put_item import XAmzTargetPutItemOrStr
from ..models.enums.x_amz_target_update_item import XAmzTargetUpdateItemOrStr
from ..server.server import Server


class Items:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ItemsWithRawResponse(client, server, auth)

    def batch_get_item2(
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
        return unwrap(self._with_raw_response.batch_get_item2(x_amz_target, request_options=request_options))

    def delete_item(
        self, x_amz_target: XAmzTargetDeleteItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a single item in a table by primary key. You can perform a conditional delete operation that deletes
        the item if it exists, or if it has an expected attribute value. In addition to deleting an item, you can also
        return the item's attribute values in the same operation, using the ReturnValues parameter. Unless you specify
        conditions, the DeleteItem is an idempotent operation; running it multiple times on the same item or attribute
        does not result in an error response. Conditional deletes are useful for deleting items only if specific
        conditions are met. If those conditions are met, DynamoDB performs the delete. Otherwise, the item is not
        deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalCheckFailedException; ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; ReplicatedWriteConflictException; RequestLimitExceeded;
                ResourceNotFoundException; ThrottlingException; TransactionConflictException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_item(x_amz_target, request_options=request_options))

    def get_item(
        self, x_amz_target: XAmzTargetGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The GetItem operation returns a set of attributes for the item with the given primary key. If there is no
        matching item, GetItem does not return any data and there will be no Item element in the response. GetItem
        provides an eventually consistent read by default. If your application requires a strongly consistent read, set
        ConsistentRead to true. Although a strongly consistent read might take more time than an eventually consistent
        read, it always returns the last updated value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_item(x_amz_target, request_options=request_options))

    def put_item(
        self, x_amz_target: XAmzTargetPutItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new item, or replaces an old item with a new item. If an item that has the same primary key as the
        new item already exists in the specified table, the new item completely replaces the existing item. You can
        perform a conditional put operation (add a new item if one with the specified primary key doesn't exist), or
        replace an existing item if it has certain attribute values. You can return the item's attribute values in the
        same operation, using the ReturnValues parameter. When you add an item, the primary key attributes are the only
        required attributes. Empty String and Binary attribute values are allowed. Attribute values of type String and
        Binary must have a length greater than zero if the attribute is used as a key attribute for a table or index.
        Set type attributes cannot be empty. Invalid Requests with empty values will be rejected with a
        ValidationException exception. To prevent a new item from replacing an existing item, use a conditional
        expression that contains the attribute_not_exists function with the name of the attribute being used as the
        partition key for the table. Since every record must contain that attribute, the attribute_not_exists function
        will only s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalCheckFailedException; ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; ReplicatedWriteConflictException; RequestLimitExceeded;
                ResourceNotFoundException; ThrottlingException; TransactionConflictException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_item(x_amz_target, request_options=request_options))

    def update_item(
        self, x_amz_target: XAmzTargetUpdateItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Edits an existing item's attributes, or adds a new item to the table if it does not already exist. You can
        put, delete, or add attribute values. You can also perform a conditional update on an existing item (insert a
        new attribute name-value pair if it doesn't exist, or replace an existing name-value pair if it has certain
        expected attribute values). You can also return the item's attribute values in the same UpdateItem operation
        using the ReturnValues parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalCheckFailedException; ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; ReplicatedWriteConflictException; RequestLimitExceeded;
                ResourceNotFoundException; ThrottlingException; TransactionConflictException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_item(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ItemsWithRawResponse:
        return self._with_raw_response


class AsyncItems:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncItemsWithRawResponse(client, server, auth)

    async def batch_get_item2(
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
        return unwrap(await self._with_raw_response.batch_get_item2(x_amz_target, request_options=request_options))

    async def delete_item(
        self, x_amz_target: XAmzTargetDeleteItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a single item in a table by primary key. You can perform a conditional delete operation that deletes
        the item if it exists, or if it has an expected attribute value. In addition to deleting an item, you can also
        return the item's attribute values in the same operation, using the ReturnValues parameter. Unless you specify
        conditions, the DeleteItem is an idempotent operation; running it multiple times on the same item or attribute
        does not result in an error response. Conditional deletes are useful for deleting items only if specific
        conditions are met. If those conditions are met, DynamoDB performs the delete. Otherwise, the item is not
        deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalCheckFailedException; ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; ReplicatedWriteConflictException; RequestLimitExceeded;
                ResourceNotFoundException; ThrottlingException; TransactionConflictException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_item(x_amz_target, request_options=request_options))

    async def get_item(
        self, x_amz_target: XAmzTargetGetItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The GetItem operation returns a set of attributes for the item with the given primary key. If there is no
        matching item, GetItem does not return any data and there will be no Item element in the response. GetItem
        provides an eventually consistent read by default. If your application requires a strongly consistent read, set
        ConsistentRead to true. Although a strongly consistent read might take more time than an eventually consistent
        read, it always returns the last updated value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_item(x_amz_target, request_options=request_options))

    async def put_item(
        self, x_amz_target: XAmzTargetPutItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new item, or replaces an old item with a new item. If an item that has the same primary key as the
        new item already exists in the specified table, the new item completely replaces the existing item. You can
        perform a conditional put operation (add a new item if one with the specified primary key doesn't exist), or
        replace an existing item if it has certain attribute values. You can return the item's attribute values in the
        same operation, using the ReturnValues parameter. When you add an item, the primary key attributes are the only
        required attributes. Empty String and Binary attribute values are allowed. Attribute values of type String and
        Binary must have a length greater than zero if the attribute is used as a key attribute for a table or index.
        Set type attributes cannot be empty. Invalid Requests with empty values will be rejected with a
        ValidationException exception. To prevent a new item from replacing an existing item, use a conditional
        expression that contains the attribute_not_exists function with the name of the attribute being used as the
        partition key for the table. Since every record must contain that attribute, the attribute_not_exists function
        will only s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalCheckFailedException; ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; ReplicatedWriteConflictException; RequestLimitExceeded;
                ResourceNotFoundException; ThrottlingException; TransactionConflictException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_item(x_amz_target, request_options=request_options))

    async def update_item(
        self, x_amz_target: XAmzTargetUpdateItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Edits an existing item's attributes, or adds a new item to the table if it does not already exist. You can
        put, delete, or add attribute values. You can also perform a conditional update on an existing item (insert a
        new attribute name-value pair if it doesn't exist, or replace an existing name-value pair if it has certain
        expected attribute values). You can also return the item's attribute values in the same UpdateItem operation
        using the ReturnValues parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalCheckFailedException; ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; ReplicatedWriteConflictException; RequestLimitExceeded;
                ResourceNotFoundException; ThrottlingException; TransactionConflictException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_item(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncItemsWithRawResponse:
        return self._with_raw_response


class ItemsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_item2(
        self, x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetItem2ErrorBody]:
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
            error_mapper=batch_get_item2_error_mapper,
            request_options=request_options,
        )

    def delete_item(
        self, x_amz_target: XAmzTargetDeleteItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteItemErrorBody]:
        """Deletes a single item in a table by primary key. You can perform a conditional delete operation that deletes
        the item if it exists, or if it has an expected attribute value. In addition to deleting an item, you can also
        return the item's attribute values in the same operation, using the ReturnValues parameter. Unless you specify
        conditions, the DeleteItem is an idempotent operation; running it multiple times on the same item or attribute
        does not result in an error response. Conditional deletes are useful for deleting items only if specific
        conditions are met. If those conditions are met, DynamoDB performs the delete. Otherwise, the item is not
        deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteItem"),
            headers=[
                param[XAmzTargetDeleteItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_item_error_mapper,
            request_options=request_options,
        )

    def get_item(
        self, x_amz_target: XAmzTargetGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetItemErrorBody]:
        """The GetItem operation returns a set of attributes for the item with the given primary key. If there is no
        matching item, GetItem does not return any data and there will be no Item element in the response. GetItem
        provides an eventually consistent read by default. If your application requires a strongly consistent read, set
        ConsistentRead to true. Although a strongly consistent read might take more time than an eventually consistent
        read, it always returns the last updated value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetItem"),
            headers=[
                param[XAmzTargetGetItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_item_error_mapper,
            request_options=request_options,
        )

    def put_item(
        self, x_amz_target: XAmzTargetPutItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutItemErrorBody]:
        """Creates a new item, or replaces an old item with a new item. If an item that has the same primary key as the
        new item already exists in the specified table, the new item completely replaces the existing item. You can
        perform a conditional put operation (add a new item if one with the specified primary key doesn't exist), or
        replace an existing item if it has certain attribute values. You can return the item's attribute values in the
        same operation, using the ReturnValues parameter. When you add an item, the primary key attributes are the only
        required attributes. Empty String and Binary attribute values are allowed. Attribute values of type String and
        Binary must have a length greater than zero if the attribute is used as a key attribute for a table or index.
        Set type attributes cannot be empty. Invalid Requests with empty values will be rejected with a
        ValidationException exception. To prevent a new item from replacing an existing item, use a conditional
        expression that contains the attribute_not_exists function with the name of the attribute being used as the
        partition key for the table. Since every record must contain that attribute, the attribute_not_exists function
        will only s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutItem"),
            headers=[
                param[XAmzTargetPutItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_item_error_mapper,
            request_options=request_options,
        )

    def update_item(
        self, x_amz_target: XAmzTargetUpdateItemOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateItemErrorBody]:
        """Edits an existing item's attributes, or adds a new item to the table if it does not already exist. You can
        put, delete, or add attribute values. You can also perform a conditional update on an existing item (insert a
        new attribute name-value pair if it doesn't exist, or replace an existing name-value pair if it has certain
        expected attribute values). You can also return the item's attribute values in the same UpdateItem operation
        using the ReturnValues parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateItem"),
            headers=[
                param[XAmzTargetUpdateItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_item_error_mapper,
            request_options=request_options,
        )


class AsyncItemsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_item2(
        self, x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetItem2ErrorBody]:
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
            error_mapper=batch_get_item2_error_mapper,
            request_options=request_options,
        )

    async def delete_item(
        self, x_amz_target: XAmzTargetDeleteItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteItemErrorBody]:
        """Deletes a single item in a table by primary key. You can perform a conditional delete operation that deletes
        the item if it exists, or if it has an expected attribute value. In addition to deleting an item, you can also
        return the item's attribute values in the same operation, using the ReturnValues parameter. Unless you specify
        conditions, the DeleteItem is an idempotent operation; running it multiple times on the same item or attribute
        does not result in an error response. Conditional deletes are useful for deleting items only if specific
        conditions are met. If those conditions are met, DynamoDB performs the delete. Otherwise, the item is not
        deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteItem"),
            headers=[
                param[XAmzTargetDeleteItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_item_error_mapper,
            request_options=request_options,
        )

    async def get_item(
        self, x_amz_target: XAmzTargetGetItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetItemErrorBody]:
        """The GetItem operation returns a set of attributes for the item with the given primary key. If there is no
        matching item, GetItem does not return any data and there will be no Item element in the response. GetItem
        provides an eventually consistent read by default. If your application requires a strongly consistent read, set
        ConsistentRead to true. Although a strongly consistent read might take more time than an eventually consistent
        read, it always returns the last updated value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetItem"),
            headers=[
                param[XAmzTargetGetItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_item_error_mapper,
            request_options=request_options,
        )

    async def put_item(
        self, x_amz_target: XAmzTargetPutItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutItemErrorBody]:
        """Creates a new item, or replaces an old item with a new item. If an item that has the same primary key as the
        new item already exists in the specified table, the new item completely replaces the existing item. You can
        perform a conditional put operation (add a new item if one with the specified primary key doesn't exist), or
        replace an existing item if it has certain attribute values. You can return the item's attribute values in the
        same operation, using the ReturnValues parameter. When you add an item, the primary key attributes are the only
        required attributes. Empty String and Binary attribute values are allowed. Attribute values of type String and
        Binary must have a length greater than zero if the attribute is used as a key attribute for a table or index.
        Set type attributes cannot be empty. Invalid Requests with empty values will be rejected with a
        ValidationException exception. To prevent a new item from replacing an existing item, use a conditional
        expression that contains the attribute_not_exists function with the name of the attribute being used as the
        partition key for the table. Since every record must contain that attribute, the attribute_not_exists function
        will only s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutItem"),
            headers=[
                param[XAmzTargetPutItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_item_error_mapper,
            request_options=request_options,
        )

    async def update_item(
        self, x_amz_target: XAmzTargetUpdateItemOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateItemErrorBody]:
        """Edits an existing item's attributes, or adds a new item to the table if it does not already exist. You can
        put, delete, or add attribute values. You can also perform a conditional update on an existing item (insert a
        new attribute name-value pair if it doesn't exist, or replace an existing name-value pair if it has certain
        expected attribute values). You can also return the item's attribute values in the same UpdateItem operation
        using the ReturnValues parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateItem"),
            headers=[
                param[XAmzTargetUpdateItemOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_item_error_mapper,
            request_options=request_options,
        )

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
from ..errors.execute_transaction2_error import ExecuteTransaction2ErrorBody, execute_transaction2_error_mapper
from ..errors.transact_get_items2_error import TransactGetItems2ErrorBody, transact_get_items2_error_mapper
from ..errors.transact_write_items2_error import TransactWriteItems2ErrorBody, transact_write_items2_error_mapper
from ..models.enums.x_amz_target_execute_transaction import XAmzTargetExecuteTransactionOrStr
from ..models.enums.x_amz_target_transact_get_items import XAmzTargetTransactGetItemsOrStr
from ..models.enums.x_amz_target_transact_write_items import XAmzTargetTransactWriteItemsOrStr
from ..server.server import Server


class Transactions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransactionsWithRawResponse(client, server, auth)

    def execute_transaction2(
        self, x_amz_target: XAmzTargetExecuteTransactionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This operation allows you to perform transactional reads or writes on data stored in DynamoDB, using PartiQL.
        The entire transaction must consist of either read statements or write statements, you cannot mix both in one
        transaction. The EXISTS function is an exception and can be used to check the condition of specific attributes
        of the item in a similar manner to ConditionCheck in the TransactWriteItems API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentParameterMismatchException; ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException; TransactionCanceledException;
                TransactionInProgressException InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.execute_transaction2(x_amz_target, request_options=request_options))

    def transact_get_items2(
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
        return unwrap(self._with_raw_response.transact_get_items2(x_amz_target, request_options=request_options))

    def transact_write_items2(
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
        return unwrap(self._with_raw_response.transact_write_items2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TransactionsWithRawResponse:
        return self._with_raw_response


class AsyncTransactions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransactionsWithRawResponse(client, server, auth)

    async def execute_transaction2(
        self,
        x_amz_target: XAmzTargetExecuteTransactionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation allows you to perform transactional reads or writes on data stored in DynamoDB, using PartiQL.
        The entire transaction must consist of either read statements or write statements, you cannot mix both in one
        transaction. The EXISTS function is an exception and can be used to check the condition of specific attributes
        of the item in a similar manner to ConditionCheck in the TransactWriteItems API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentParameterMismatchException; ProvisionedThroughputExceededException;
                RequestLimitExceeded; ResourceNotFoundException; ThrottlingException; TransactionCanceledException;
                TransactionInProgressException InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.execute_transaction2(x_amz_target, request_options=request_options))

    async def transact_get_items2(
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
        return unwrap(await self._with_raw_response.transact_get_items2(x_amz_target, request_options=request_options))

    async def transact_write_items2(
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
        return unwrap(
            await self._with_raw_response.transact_write_items2(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTransactionsWithRawResponse:
        return self._with_raw_response


class TransactionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def execute_transaction2(
        self, x_amz_target: XAmzTargetExecuteTransactionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ExecuteTransaction2ErrorBody]:
        """This operation allows you to perform transactional reads or writes on data stored in DynamoDB, using PartiQL.
        The entire transaction must consist of either read statements or write statements, you cannot mix both in one
        transaction. The EXISTS function is an exception and can be used to check the condition of specific attributes
        of the item in a similar manner to ConditionCheck in the TransactWriteItems API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExecuteTransaction"),
            headers=[
                param[XAmzTargetExecuteTransactionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=execute_transaction2_error_mapper,
            request_options=request_options,
        )

    def transact_get_items2(
        self, x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TransactGetItems2ErrorBody]:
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
            error_mapper=transact_get_items2_error_mapper,
            request_options=request_options,
        )

    def transact_write_items2(
        self, x_amz_target: XAmzTargetTransactWriteItemsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TransactWriteItems2ErrorBody]:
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
            error_mapper=transact_write_items2_error_mapper,
            request_options=request_options,
        )


class AsyncTransactionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def execute_transaction2(
        self,
        x_amz_target: XAmzTargetExecuteTransactionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecuteTransaction2ErrorBody]:
        """This operation allows you to perform transactional reads or writes on data stored in DynamoDB, using PartiQL.
        The entire transaction must consist of either read statements or write statements, you cannot mix both in one
        transaction. The EXISTS function is an exception and can be used to check the condition of specific attributes
        of the item in a similar manner to ConditionCheck in the TransactWriteItems API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExecuteTransaction"),
            headers=[
                param[XAmzTargetExecuteTransactionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=execute_transaction2_error_mapper,
            request_options=request_options,
        )

    async def transact_get_items2(
        self, x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TransactGetItems2ErrorBody]:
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
            error_mapper=transact_get_items2_error_mapper,
            request_options=request_options,
        )

    async def transact_write_items2(
        self,
        x_amz_target: XAmzTargetTransactWriteItemsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TransactWriteItems2ErrorBody]:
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
            error_mapper=transact_write_items2_error_mapper,
            request_options=request_options,
        )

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
from ..errors.execute_statement_error import ExecuteStatementErrorBody, execute_statement_error_mapper
from ..errors.execute_transaction_error import ExecuteTransactionErrorBody, execute_transaction_error_mapper
from ..errors.query2_error import Query2ErrorBody, query2_error_mapper
from ..errors.scan2_error import Scan2ErrorBody, scan2_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_queries_api import XAmzTargetAmazonDynamoDbQueriesApiOrStr
from ..models.enums.x_amz_target_execute_transaction import XAmzTargetExecuteTransactionOrStr
from ..models.enums.x_amz_target_query import XAmzTargetQueryOrStr
from ..models.enums.x_amz_target_scan import XAmzTargetScanOrStr
from ..server.server import Server


class Queries:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueriesWithRawResponse(client, server, auth)

    def execute_statement(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbQueriesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This operation allows you to perform reads and singleton writes on data stored in DynamoDB, using PartiQL.
        For PartiQL reads (SELECT statement), if the total number of processed items exceeds the maximum dataset size
        limit of 1 MB, the read stops and results are returned to the user as a LastEvaluatedKey value to continue the
        read in a subsequent operation. If the filter criteria in WHERE clause does not match any data, the read will
        return an empty result set. A single SELECT statement response can return up to the maximum number of items (if
        using the Limit parameter) or a maximum of 1 MB of data (and then apply any filtering to the results using WHERE
        clause). If LastEvaluatedKey is present in the response, you need to paginate the result set. If NextToken is
        present, you need to paginate the result set and include NextToken.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalCheckFailedException; DuplicateItemException; ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; RequestLimitExceeded; ResourceNotFoundException;
                ThrottlingException; TransactionConflictException InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.execute_statement(x_amz_target, request_options=request_options))

    def execute_transaction(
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
        return unwrap(self._with_raw_response.execute_transaction(x_amz_target, request_options=request_options))

    def query2(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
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
        return unwrap(self._with_raw_response.query2(x_amz_target, request_options=request_options))

    def scan2(self, x_amz_target: XAmzTargetScanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None:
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
        return unwrap(self._with_raw_response.scan2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> QueriesWithRawResponse:
        return self._with_raw_response


class AsyncQueries:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueriesWithRawResponse(client, server, auth)

    async def execute_statement(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbQueriesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation allows you to perform reads and singleton writes on data stored in DynamoDB, using PartiQL.
        For PartiQL reads (SELECT statement), if the total number of processed items exceeds the maximum dataset size
        limit of 1 MB, the read stops and results are returned to the user as a LastEvaluatedKey value to continue the
        read in a subsequent operation. If the filter criteria in WHERE clause does not match any data, the read will
        return an empty result set. A single SELECT statement response can return up to the maximum number of items (if
        using the Limit parameter) or a maximum of 1 MB of data (and then apply any filtering to the results using WHERE
        clause). If LastEvaluatedKey is present in the response, you need to paginate the result set. If NextToken is
        present, you need to paginate the result set and include NextToken.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalCheckFailedException; DuplicateItemException; ItemCollectionSizeLimitExceededException;
                ProvisionedThroughputExceededException; RequestLimitExceeded; ResourceNotFoundException;
                ThrottlingException; TransactionConflictException InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.execute_statement(x_amz_target, request_options=request_options))

    async def execute_transaction(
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
        return unwrap(await self._with_raw_response.execute_transaction(x_amz_target, request_options=request_options))

    async def query2(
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
        return unwrap(await self._with_raw_response.query2(x_amz_target, request_options=request_options))

    async def scan2(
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
        return unwrap(await self._with_raw_response.scan2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncQueriesWithRawResponse:
        return self._with_raw_response


class QueriesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def execute_statement(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbQueriesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecuteStatementErrorBody]:
        """This operation allows you to perform reads and singleton writes on data stored in DynamoDB, using PartiQL.
        For PartiQL reads (SELECT statement), if the total number of processed items exceeds the maximum dataset size
        limit of 1 MB, the read stops and results are returned to the user as a LastEvaluatedKey value to continue the
        read in a subsequent operation. If the filter criteria in WHERE clause does not match any data, the read will
        return an empty result set. A single SELECT statement response can return up to the maximum number of items (if
        using the Limit parameter) or a maximum of 1 MB of data (and then apply any filtering to the results using WHERE
        clause). If LastEvaluatedKey is present in the response, you need to paginate the result set. If NextToken is
        present, you need to paginate the result set and include NextToken.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExecuteStatement"),
            headers=[
                param[XAmzTargetAmazonDynamoDbQueriesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=execute_statement_error_mapper,
            request_options=request_options,
        )

    def execute_transaction(
        self, x_amz_target: XAmzTargetExecuteTransactionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ExecuteTransactionErrorBody]:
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
            error_mapper=execute_transaction_error_mapper,
            request_options=request_options,
        )

    def query2(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Query2ErrorBody]:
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
            error_mapper=query2_error_mapper,
            request_options=request_options,
        )

    def scan2(
        self, x_amz_target: XAmzTargetScanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Scan2ErrorBody]:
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
            error_mapper=scan2_error_mapper,
            request_options=request_options,
        )


class AsyncQueriesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def execute_statement(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbQueriesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecuteStatementErrorBody]:
        """This operation allows you to perform reads and singleton writes on data stored in DynamoDB, using PartiQL.
        For PartiQL reads (SELECT statement), if the total number of processed items exceeds the maximum dataset size
        limit of 1 MB, the read stops and results are returned to the user as a LastEvaluatedKey value to continue the
        read in a subsequent operation. If the filter criteria in WHERE clause does not match any data, the read will
        return an empty result set. A single SELECT statement response can return up to the maximum number of items (if
        using the Limit parameter) or a maximum of 1 MB of data (and then apply any filtering to the results using WHERE
        clause). If LastEvaluatedKey is present in the response, you need to paginate the result set. If NextToken is
        present, you need to paginate the result set and include NextToken.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExecuteStatement"),
            headers=[
                param[XAmzTargetAmazonDynamoDbQueriesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=execute_statement_error_mapper,
            request_options=request_options,
        )

    async def execute_transaction(
        self,
        x_amz_target: XAmzTargetExecuteTransactionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecuteTransactionErrorBody]:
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
            error_mapper=execute_transaction_error_mapper,
            request_options=request_options,
        )

    async def query2(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Query2ErrorBody]:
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
            error_mapper=query2_error_mapper,
            request_options=request_options,
        )

    async def scan2(
        self, x_amz_target: XAmzTargetScanOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Scan2ErrorBody]:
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
            error_mapper=scan2_error_mapper,
            request_options=request_options,
        )

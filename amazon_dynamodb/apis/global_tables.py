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
from ..errors.create_global_table_error import CreateGlobalTableErrorBody, create_global_table_error_mapper
from ..errors.describe_global_table_error import DescribeGlobalTableErrorBody, describe_global_table_error_mapper
from ..errors.describe_global_table_settings_error import (
    DescribeGlobalTableSettingsErrorBody,
    describe_global_table_settings_error_mapper,
)
from ..errors.list_global_tables_error import ListGlobalTablesErrorBody, list_global_tables_error_mapper
from ..errors.update_global_table_error import UpdateGlobalTableErrorBody, update_global_table_error_mapper
from ..errors.update_global_table_settings_error import (
    UpdateGlobalTableSettingsErrorBody,
    update_global_table_settings_error_mapper,
)
from ..models.enums.x_amz_target_amazon_dynamo_db_global_tables_api import XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr
from ..models.enums.x_amz_target_describe_global_table import XAmzTargetDescribeGlobalTableOrStr
from ..models.enums.x_amz_target_describe_global_table_settings import XAmzTargetDescribeGlobalTableSettingsOrStr
from ..models.enums.x_amz_target_list_global_tables import XAmzTargetListGlobalTablesOrStr
from ..models.enums.x_amz_target_update_global_table import XAmzTargetUpdateGlobalTableOrStr
from ..models.enums.x_amz_target_update_global_table_settings import XAmzTargetUpdateGlobalTableSettingsOrStr
from ..server.server import Server


class GlobalTables:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GlobalTablesWithRawResponse(client, server, auth)

    def create_global_table(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a global table from an existing table. A global table creates a replication relationship between two
        or more DynamoDB tables with the same table name in the provided Regions. This documentation is for version
        2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global
        Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency,
        and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see
        Determining the global table version you are using. To update existing global tables from version 2017.11.29
        (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you want to add a new replica table to
        a global table, each of the following conditions must be true: The table must have the same primary key as all
        of the other replicas. The table must have the same name as all of the other replicas. The table must have
        DynamoDB Streams enabled, with the stream containing both the new and the old images of the item. None of the
        replica tables in the global table can contain any data. If global secondary indexes are specified, then

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableAlreadyExistsException; LimitExceededException; TableNotFoundException
                InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_global_table(x_amz_target, request_options=request_options))

    def describe_global_table(
        self, x_amz_target: XAmzTargetDescribeGlobalTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the specified global table. This documentation is for version 2017.11.29 (Legacy)
        of global tables, which should be avoided for new global tables. Customers should use Global Tables version
        2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes
        less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the
        global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version
        2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableNotFoundException InternalServerError InvalidEndpointException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_global_table(x_amz_target, request_options=request_options))

    def describe_global_table_settings(
        self,
        x_amz_target: XAmzTargetDescribeGlobalTableSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes Region-specific settings for a global table. This documentation is for version 2017.11.29 (Legacy)
        of global tables, which should be avoided for new global tables. Customers should use Global Tables version
        2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes
        less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the
        global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version
        2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableNotFoundException InternalServerError InvalidEndpointException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_global_table_settings(x_amz_target, request_options=request_options)
        )

    def list_global_tables(
        self, x_amz_target: XAmzTargetListGlobalTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all global tables that have a replica in the specified Region. This documentation is for version
        2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global
        Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency,
        and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see
        Determining the global table version you are using. To update existing global tables from version 2017.11.29
        (Legacy) to version 2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_global_tables(x_amz_target, request_options=request_options))

    def update_global_table(
        self, x_amz_target: XAmzTargetUpdateGlobalTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or removes replicas in the specified global table. The global table must already exist to be able to use
        this operation. Any replica to be added must be empty, have the same name as the global table, have the same key
        schema, have DynamoDB Streams enabled, and have the same provisioned and maximum write capacity units. This
        documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global
        tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides
        greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine
        which version you're using, see Determining the global table version you are using. To update existing global
        tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you are
        using global tables Version 2019.11.21 (Current) you can use UpdateTable instead. Although you can use
        UpdateGlobalTable to add replicas and remove replicas in a single request, for simplicity we recommend that you
        issue separate requests for adding or removing replicas. If global secondary indexes are specified, then t

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableNotFoundException; ReplicaAlreadyExistsException; ReplicaNotFoundException;
                TableNotFoundException InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_global_table(x_amz_target, request_options=request_options))

    def update_global_table_settings(
        self,
        x_amz_target: XAmzTargetUpdateGlobalTableSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates settings for a global table. This documentation is for version 2017.11.29 (Legacy) of global tables,
        which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current)
        when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than
        2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are
        using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see
        Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableNotFoundException; IndexNotFoundException; LimitExceededException;
                ReplicaNotFoundException; ResourceInUseException InternalServerError InvalidEndpointException ``error``
                is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_global_table_settings(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GlobalTablesWithRawResponse:
        return self._with_raw_response


class AsyncGlobalTables:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGlobalTablesWithRawResponse(client, server, auth)

    async def create_global_table(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a global table from an existing table. A global table creates a replication relationship between two
        or more DynamoDB tables with the same table name in the provided Regions. This documentation is for version
        2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global
        Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency,
        and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see
        Determining the global table version you are using. To update existing global tables from version 2017.11.29
        (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you want to add a new replica table to
        a global table, each of the following conditions must be true: The table must have the same primary key as all
        of the other replicas. The table must have the same name as all of the other replicas. The table must have
        DynamoDB Streams enabled, with the stream containing both the new and the old images of the item. None of the
        replica tables in the global table can contain any data. If global secondary indexes are specified, then

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableAlreadyExistsException; LimitExceededException; TableNotFoundException
                InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_global_table(x_amz_target, request_options=request_options))

    async def describe_global_table(
        self,
        x_amz_target: XAmzTargetDescribeGlobalTableOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the specified global table. This documentation is for version 2017.11.29 (Legacy)
        of global tables, which should be avoided for new global tables. Customers should use Global Tables version
        2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes
        less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the
        global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version
        2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableNotFoundException InternalServerError InvalidEndpointException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_global_table(x_amz_target, request_options=request_options)
        )

    async def describe_global_table_settings(
        self,
        x_amz_target: XAmzTargetDescribeGlobalTableSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes Region-specific settings for a global table. This documentation is for version 2017.11.29 (Legacy)
        of global tables, which should be avoided for new global tables. Customers should use Global Tables version
        2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes
        less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the
        global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version
        2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableNotFoundException InternalServerError InvalidEndpointException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_global_table_settings(x_amz_target, request_options=request_options)
        )

    async def list_global_tables(
        self, x_amz_target: XAmzTargetListGlobalTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all global tables that have a replica in the specified Region. This documentation is for version
        2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global
        Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency,
        and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see
        Determining the global table version you are using. To update existing global tables from version 2017.11.29
        (Legacy) to version 2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_global_tables(x_amz_target, request_options=request_options))

    async def update_global_table(
        self,
        x_amz_target: XAmzTargetUpdateGlobalTableOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or removes replicas in the specified global table. The global table must already exist to be able to use
        this operation. Any replica to be added must be empty, have the same name as the global table, have the same key
        schema, have DynamoDB Streams enabled, and have the same provisioned and maximum write capacity units. This
        documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global
        tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides
        greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine
        which version you're using, see Determining the global table version you are using. To update existing global
        tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you are
        using global tables Version 2019.11.21 (Current) you can use UpdateTable instead. Although you can use
        UpdateGlobalTable to add replicas and remove replicas in a single request, for simplicity we recommend that you
        issue separate requests for adding or removing replicas. If global secondary indexes are specified, then t

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableNotFoundException; ReplicaAlreadyExistsException; ReplicaNotFoundException;
                TableNotFoundException InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_global_table(x_amz_target, request_options=request_options))

    async def update_global_table_settings(
        self,
        x_amz_target: XAmzTargetUpdateGlobalTableSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates settings for a global table. This documentation is for version 2017.11.29 (Legacy) of global tables,
        which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current)
        when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than
        2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are
        using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see
        Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalTableNotFoundException; IndexNotFoundException; LimitExceededException;
                ReplicaNotFoundException; ResourceInUseException InternalServerError InvalidEndpointException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_global_table_settings(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGlobalTablesWithRawResponse:
        return self._with_raw_response


class GlobalTablesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_global_table(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGlobalTableErrorBody]:
        """Creates a global table from an existing table. A global table creates a replication relationship between two
        or more DynamoDB tables with the same table name in the provided Regions. This documentation is for version
        2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global
        Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency,
        and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see
        Determining the global table version you are using. To update existing global tables from version 2017.11.29
        (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you want to add a new replica table to
        a global table, each of the following conditions must be true: The table must have the same primary key as all
        of the other replicas. The table must have the same name as all of the other replicas. The table must have
        DynamoDB Streams enabled, with the stream containing both the new and the old images of the item. None of the
        replica tables in the global table can contain any data. If global secondary indexes are specified, then

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGlobalTable"),
            headers=[
                param[XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_global_table_error_mapper,
            request_options=request_options,
        )

    def describe_global_table(
        self, x_amz_target: XAmzTargetDescribeGlobalTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeGlobalTableErrorBody]:
        """Returns information about the specified global table. This documentation is for version 2017.11.29 (Legacy)
        of global tables, which should be avoided for new global tables. Customers should use Global Tables version
        2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes
        less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the
        global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version
        2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGlobalTable"),
            headers=[
                param[XAmzTargetDescribeGlobalTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_global_table_error_mapper,
            request_options=request_options,
        )

    def describe_global_table_settings(
        self,
        x_amz_target: XAmzTargetDescribeGlobalTableSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGlobalTableSettingsErrorBody]:
        """Describes Region-specific settings for a global table. This documentation is for version 2017.11.29 (Legacy)
        of global tables, which should be avoided for new global tables. Customers should use Global Tables version
        2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes
        less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the
        global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version
        2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGlobalTableSettings"),
            headers=[
                param[XAmzTargetDescribeGlobalTableSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_global_table_settings_error_mapper,
            request_options=request_options,
        )

    def list_global_tables(
        self, x_amz_target: XAmzTargetListGlobalTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGlobalTablesErrorBody]:
        """Lists all global tables that have a replica in the specified Region. This documentation is for version
        2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global
        Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency,
        and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see
        Determining the global table version you are using. To update existing global tables from version 2017.11.29
        (Legacy) to version 2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGlobalTables"),
            headers=[
                param[XAmzTargetListGlobalTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_global_tables_error_mapper,
            request_options=request_options,
        )

    def update_global_table(
        self, x_amz_target: XAmzTargetUpdateGlobalTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateGlobalTableErrorBody]:
        """Adds or removes replicas in the specified global table. The global table must already exist to be able to use
        this operation. Any replica to be added must be empty, have the same name as the global table, have the same key
        schema, have DynamoDB Streams enabled, and have the same provisioned and maximum write capacity units. This
        documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global
        tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides
        greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine
        which version you're using, see Determining the global table version you are using. To update existing global
        tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you are
        using global tables Version 2019.11.21 (Current) you can use UpdateTable instead. Although you can use
        UpdateGlobalTable to add replicas and remove replicas in a single request, for simplicity we recommend that you
        issue separate requests for adding or removing replicas. If global secondary indexes are specified, then t

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateGlobalTable"),
            headers=[
                param[XAmzTargetUpdateGlobalTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_global_table_error_mapper,
            request_options=request_options,
        )

    def update_global_table_settings(
        self,
        x_amz_target: XAmzTargetUpdateGlobalTableSettingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateGlobalTableSettingsErrorBody]:
        """Updates settings for a global table. This documentation is for version 2017.11.29 (Legacy) of global tables,
        which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current)
        when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than
        2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are
        using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see
        Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateGlobalTableSettings"),
            headers=[
                param[XAmzTargetUpdateGlobalTableSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_global_table_settings_error_mapper,
            request_options=request_options,
        )


class AsyncGlobalTablesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_global_table(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGlobalTableErrorBody]:
        """Creates a global table from an existing table. A global table creates a replication relationship between two
        or more DynamoDB tables with the same table name in the provided Regions. This documentation is for version
        2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global
        Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency,
        and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see
        Determining the global table version you are using. To update existing global tables from version 2017.11.29
        (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you want to add a new replica table to
        a global table, each of the following conditions must be true: The table must have the same primary key as all
        of the other replicas. The table must have the same name as all of the other replicas. The table must have
        DynamoDB Streams enabled, with the stream containing both the new and the old images of the item. None of the
        replica tables in the global table can contain any data. If global secondary indexes are specified, then

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGlobalTable"),
            headers=[
                param[XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_global_table_error_mapper,
            request_options=request_options,
        )

    async def describe_global_table(
        self,
        x_amz_target: XAmzTargetDescribeGlobalTableOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGlobalTableErrorBody]:
        """Returns information about the specified global table. This documentation is for version 2017.11.29 (Legacy)
        of global tables, which should be avoided for new global tables. Customers should use Global Tables version
        2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes
        less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the
        global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version
        2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGlobalTable"),
            headers=[
                param[XAmzTargetDescribeGlobalTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_global_table_error_mapper,
            request_options=request_options,
        )

    async def describe_global_table_settings(
        self,
        x_amz_target: XAmzTargetDescribeGlobalTableSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGlobalTableSettingsErrorBody]:
        """Describes Region-specific settings for a global table. This documentation is for version 2017.11.29 (Legacy)
        of global tables, which should be avoided for new global tables. Customers should use Global Tables version
        2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes
        less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the
        global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version
        2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGlobalTableSettings"),
            headers=[
                param[XAmzTargetDescribeGlobalTableSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_global_table_settings_error_mapper,
            request_options=request_options,
        )

    async def list_global_tables(
        self, x_amz_target: XAmzTargetListGlobalTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGlobalTablesErrorBody]:
        """Lists all global tables that have a replica in the specified Region. This documentation is for version
        2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global
        Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency,
        and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see
        Determining the global table version you are using. To update existing global tables from version 2017.11.29
        (Legacy) to version 2019.11.21 (Current), see Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGlobalTables"),
            headers=[
                param[XAmzTargetListGlobalTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_global_tables_error_mapper,
            request_options=request_options,
        )

    async def update_global_table(
        self,
        x_amz_target: XAmzTargetUpdateGlobalTableOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateGlobalTableErrorBody]:
        """Adds or removes replicas in the specified global table. The global table must already exist to be able to use
        this operation. Any replica to be added must be empty, have the same name as the global table, have the same key
        schema, have DynamoDB Streams enabled, and have the same provisioned and maximum write capacity units. This
        documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global
        tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides
        greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine
        which version you're using, see Determining the global table version you are using. To update existing global
        tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you are
        using global tables Version 2019.11.21 (Current) you can use UpdateTable instead. Although you can use
        UpdateGlobalTable to add replicas and remove replicas in a single request, for simplicity we recommend that you
        issue separate requests for adding or removing replicas. If global secondary indexes are specified, then t

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateGlobalTable"),
            headers=[
                param[XAmzTargetUpdateGlobalTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_global_table_error_mapper,
            request_options=request_options,
        )

    async def update_global_table_settings(
        self,
        x_amz_target: XAmzTargetUpdateGlobalTableSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateGlobalTableSettingsErrorBody]:
        """Updates settings for a global table. This documentation is for version 2017.11.29 (Legacy) of global tables,
        which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current)
        when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than
        2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are
        using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see
        Upgrading global tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateGlobalTableSettings"),
            headers=[
                param[XAmzTargetUpdateGlobalTableSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_global_table_settings_error_mapper,
            request_options=request_options,
        )

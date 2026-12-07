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
from ..errors.describe_export_error import DescribeExportErrorBody, describe_export_error_mapper
from ..errors.describe_import_error import DescribeImportErrorBody, describe_import_error_mapper
from ..errors.export_table_to_point_in_time_error import (
    ExportTableToPointInTimeErrorBody,
    export_table_to_point_in_time_error_mapper,
)
from ..errors.import_table_error import ImportTableErrorBody, import_table_error_mapper
from ..errors.list_exports_error import ListExportsErrorBody, list_exports_error_mapper
from ..errors.list_imports_error import ListImportsErrorBody, list_imports_error_mapper
from ..models.enums.x_amz_target_amazon_dynamo_db_exports_imports_api import (
    XAmzTargetAmazonDynamoDbExportsImportsApiOrStr,
)
from ..models.enums.x_amz_target_describe_export import XAmzTargetDescribeExportOrStr
from ..models.enums.x_amz_target_describe_import import XAmzTargetDescribeImportOrStr
from ..models.enums.x_amz_target_import_table import XAmzTargetImportTableOrStr
from ..models.enums.x_amz_target_list_exports import XAmzTargetListExportsOrStr
from ..models.enums.x_amz_target_list_imports import XAmzTargetListImportsOrStr
from ..server.server import Server


class ExportsImports:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExportsImportsWithRawResponse(client, server, auth)

    def describe_export(
        self, x_amz_target: XAmzTargetDescribeExportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes an existing table export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExportNotFoundException; LimitExceededException InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_export(x_amz_target, request_options=request_options))

    def describe_import(
        self, x_amz_target: XAmzTargetDescribeImportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Represents the properties of the import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImportNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_import(x_amz_target, request_options=request_options))

    def export_table_to_point_in_time(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbExportsImportsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exports table data to an S3 bucket. The table must have point in time recovery enabled, and you can export
        data from any time within the point in time recovery window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExportConflictException; InvalidExportTimeException; LimitExceededException;
                PointInTimeRecoveryUnavailableException; TableNotFoundException InternalServerError ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.export_table_to_point_in_time(x_amz_target, request_options=request_options)
        )

    def import_table(
        self, x_amz_target: XAmzTargetImportTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Imports table data from an S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImportConflictException; LimitExceededException; ResourceInUseException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.import_table(x_amz_target, request_options=request_options))

    def list_exports(
        self, x_amz_target: XAmzTargetListExportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists completed exports within the past 90 days, in reverse alphanumeric order of ExportArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError LimitExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_exports(x_amz_target, request_options=request_options))

    def list_imports(
        self, x_amz_target: XAmzTargetListImportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists completed imports within the past 90 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_imports(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ExportsImportsWithRawResponse:
        return self._with_raw_response


class AsyncExportsImports:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExportsImportsWithRawResponse(client, server, auth)

    async def describe_export(
        self, x_amz_target: XAmzTargetDescribeExportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes an existing table export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExportNotFoundException; LimitExceededException InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_export(x_amz_target, request_options=request_options))

    async def describe_import(
        self, x_amz_target: XAmzTargetDescribeImportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Represents the properties of the import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImportNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_import(x_amz_target, request_options=request_options))

    async def export_table_to_point_in_time(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbExportsImportsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exports table data to an S3 bucket. The table must have point in time recovery enabled, and you can export
        data from any time within the point in time recovery window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExportConflictException; InvalidExportTimeException; LimitExceededException;
                PointInTimeRecoveryUnavailableException; TableNotFoundException InternalServerError ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.export_table_to_point_in_time(x_amz_target, request_options=request_options)
        )

    async def import_table(
        self, x_amz_target: XAmzTargetImportTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Imports table data from an S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ImportConflictException; LimitExceededException; ResourceInUseException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.import_table(x_amz_target, request_options=request_options))

    async def list_exports(
        self, x_amz_target: XAmzTargetListExportsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists completed exports within the past 90 days, in reverse alphanumeric order of ExportArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError LimitExceededException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_exports(x_amz_target, request_options=request_options))

    async def list_imports(
        self, x_amz_target: XAmzTargetListImportsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists completed imports within the past 90 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_imports(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncExportsImportsWithRawResponse:
        return self._with_raw_response


class ExportsImportsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_export(
        self, x_amz_target: XAmzTargetDescribeExportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeExportErrorBody]:
        """Describes an existing table export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExport"),
            headers=[
                param[XAmzTargetDescribeExportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_export_error_mapper,
            request_options=request_options,
        )

    def describe_import(
        self, x_amz_target: XAmzTargetDescribeImportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeImportErrorBody]:
        """Represents the properties of the import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImport"),
            headers=[
                param[XAmzTargetDescribeImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_import_error_mapper,
            request_options=request_options,
        )

    def export_table_to_point_in_time(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbExportsImportsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportTableToPointInTimeErrorBody]:
        """Exports table data to an S3 bucket. The table must have point in time recovery enabled, and you can export
        data from any time within the point in time recovery window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExportTableToPointInTime"),
            headers=[
                param[XAmzTargetAmazonDynamoDbExportsImportsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_table_to_point_in_time_error_mapper,
            request_options=request_options,
        )

    def import_table(
        self, x_amz_target: XAmzTargetImportTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportTableErrorBody]:
        """Imports table data from an S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportTable"),
            headers=[
                param[XAmzTargetImportTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=import_table_error_mapper,
            request_options=request_options,
        )

    def list_exports(
        self, x_amz_target: XAmzTargetListExportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExportsErrorBody]:
        """Lists completed exports within the past 90 days, in reverse alphanumeric order of ExportArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListExports"),
            headers=[
                param[XAmzTargetListExportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_exports_error_mapper,
            request_options=request_options,
        )

    def list_imports(
        self, x_amz_target: XAmzTargetListImportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListImportsErrorBody]:
        """Lists completed imports within the past 90 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImports"),
            headers=[
                param[XAmzTargetListImportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_imports_error_mapper,
            request_options=request_options,
        )


class AsyncExportsImportsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_export(
        self, x_amz_target: XAmzTargetDescribeExportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeExportErrorBody]:
        """Describes an existing table export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExport"),
            headers=[
                param[XAmzTargetDescribeExportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_export_error_mapper,
            request_options=request_options,
        )

    async def describe_import(
        self, x_amz_target: XAmzTargetDescribeImportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeImportErrorBody]:
        """Represents the properties of the import.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeImport"),
            headers=[
                param[XAmzTargetDescribeImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_import_error_mapper,
            request_options=request_options,
        )

    async def export_table_to_point_in_time(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbExportsImportsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportTableToPointInTimeErrorBody]:
        """Exports table data to an S3 bucket. The table must have point in time recovery enabled, and you can export
        data from any time within the point in time recovery window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExportTableToPointInTime"),
            headers=[
                param[XAmzTargetAmazonDynamoDbExportsImportsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_table_to_point_in_time_error_mapper,
            request_options=request_options,
        )

    async def import_table(
        self, x_amz_target: XAmzTargetImportTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportTableErrorBody]:
        """Imports table data from an S3 bucket.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportTable"),
            headers=[
                param[XAmzTargetImportTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=import_table_error_mapper,
            request_options=request_options,
        )

    async def list_exports(
        self, x_amz_target: XAmzTargetListExportsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExportsErrorBody]:
        """Lists completed exports within the past 90 days, in reverse alphanumeric order of ExportArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListExports"),
            headers=[
                param[XAmzTargetListExportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_exports_error_mapper,
            request_options=request_options,
        )

    async def list_imports(
        self, x_amz_target: XAmzTargetListImportsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListImportsErrorBody]:
        """Lists completed imports within the past 90 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListImports"),
            headers=[
                param[XAmzTargetListImportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_imports_error_mapper,
            request_options=request_options,
        )

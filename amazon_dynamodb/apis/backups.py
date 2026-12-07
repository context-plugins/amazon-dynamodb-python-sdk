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
from ..errors.create_backup_error import CreateBackupErrorBody, create_backup_error_mapper
from ..errors.delete_backup_error import DeleteBackupErrorBody, delete_backup_error_mapper
from ..errors.describe_backup_error import DescribeBackupErrorBody, describe_backup_error_mapper
from ..errors.describe_continuous_backups_error import (
    DescribeContinuousBackupsErrorBody,
    describe_continuous_backups_error_mapper,
)
from ..errors.list_backups_error import ListBackupsErrorBody, list_backups_error_mapper
from ..errors.restore_table_from_backup_error import (
    RestoreTableFromBackupErrorBody,
    restore_table_from_backup_error_mapper,
)
from ..errors.restore_table_to_point_in_time_error import (
    RestoreTableToPointInTimeErrorBody,
    restore_table_to_point_in_time_error_mapper,
)
from ..errors.update_continuous_backups_error import (
    UpdateContinuousBackupsErrorBody,
    update_continuous_backups_error_mapper,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_backup import XAmzTargetDeleteBackupOrStr
from ..models.enums.x_amz_target_describe_backup import XAmzTargetDescribeBackupOrStr
from ..models.enums.x_amz_target_describe_continuous_backups import XAmzTargetDescribeContinuousBackupsOrStr
from ..models.enums.x_amz_target_list_backups import XAmzTargetListBackupsOrStr
from ..models.enums.x_amz_target_restore_table_from_backup import XAmzTargetRestoreTableFromBackupOrStr
from ..models.enums.x_amz_target_restore_table_to_point_in_time import XAmzTargetRestoreTableToPointInTimeOrStr
from ..models.enums.x_amz_target_update_continuous_backups import XAmzTargetUpdateContinuousBackupsOrStr
from ..server.server import Server


class Backups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BackupsWithRawResponse(client, server, auth)

    def create_backup(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a backup for an existing table. Each time you create an on-demand backup, the entire table data is
        backed up. There is no limit to the number of on-demand backups that can be taken. When you create an on-demand
        backup, a time marker of the request is cataloged, and the backup is created asynchronously, by applying all
        changes until the time of the request to the last full table snapshot. Backup requests are processed
        instantaneously and become available for restore within minutes. You can call CreateBackup at a maximum rate of
        50 times per second. All backups in DynamoDB work without consuming any provisioned throughput on the table. If
        you submit a backup request on 2018-12-14 at 14:25:00, the backup is guaranteed to contain all data committed to
        the table up to 14:24:00, and data committed after 14:26:00 will not be. The backup might contain data
        modifications made between 14:24:00 and 14:26:00. On-demand backup does not support causal consistency. Along
        with data, the following are also included on the backups: Global secondary indexes (GSIs) Local secondary
        indexes (LSIs) Streams Provisioned read and write capacity

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackupInUseException; ContinuousBackupsUnavailableException; LimitExceededException;
                TableInUseException; TableNotFoundException InternalServerError InvalidEndpointException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_backup(x_amz_target, request_options=request_options))

    def delete_backup(
        self, x_amz_target: XAmzTargetDeleteBackupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an existing backup of a table. You can call DeleteBackup at a maximum rate of 10 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackupInUseException; BackupNotFoundException; LimitExceededException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_backup(x_amz_target, request_options=request_options))

    def describe_backup(
        self, x_amz_target: XAmzTargetDescribeBackupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes an existing backup of a table. You can call DescribeBackup at a maximum rate of 10 times per
        second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackupNotFoundException InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_backup(x_amz_target, request_options=request_options))

    def describe_continuous_backups(
        self,
        x_amz_target: XAmzTargetDescribeContinuousBackupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Checks the status of continuous backups and point in time recovery on the specified table. Continuous backups
        are ENABLED on all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus
        will be set to ENABLED. After continuous backups and point in time recovery are enabled, you can restore to any
        point in time within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is
        typically 5 minutes before the current time. You can restore your table to any point in time in the last 35
        days. You can set the recovery period to any value between 1 and 35 days. You can call DescribeContinuousBackups
        at a maximum rate of 10 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException TableNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_continuous_backups(x_amz_target, request_options=request_options)
        )

    def list_backups(
        self, x_amz_target: XAmzTargetListBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List DynamoDB backups that are associated with an Amazon Web Services account and weren't made with Amazon
        Web Services Backup. To list these backups for a given table, specify TableName. ListBackups returns a paginated
        list of results with at most 1 MB worth of items in a page. You can also specify a maximum number of entries to
        be returned in a page. In the request, start time is inclusive, but end time is exclusive. Note that these
        boundaries are for the time at which the original backup was requested. You can call ListBackups a maximum of
        five times per second. If you want to retrieve the complete list of backups made with Amazon Web Services
        Backup, use the Amazon Web Services Backup list API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_backups(x_amz_target, request_options=request_options))

    def restore_table_from_backup(
        self,
        x_amz_target: XAmzTargetRestoreTableFromBackupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new table from an existing backup. Any number of users can execute up to 50 concurrent restores
        (any type of restore) in a given account. You can call RestoreTableFromBackup at a maximum rate of 10 times per
        second. You must manually set up the following on the restored table: Auto scaling policies IAM policies Amazon
        CloudWatch metrics and alarms Tags Stream settings Time to Live (TTL) settings

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackupInUseException; BackupNotFoundException; LimitExceededException;
                TableAlreadyExistsException; TableInUseException InternalServerError InvalidEndpointException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.restore_table_from_backup(x_amz_target, request_options=request_options))

    def restore_table_to_point_in_time(
        self,
        x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Restores the specified table to the specified point in time within EarliestRestorableDateTime and
        LatestRestorableDateTime. You can restore your table to any point in time in the last 35 days. You can set the
        recovery period to any value between 1 and 35 days. Any number of users can execute up to 50 concurrent restores
        (any type of restore) in a given account. When you restore using point in time recovery, DynamoDB restores your
        table data to the state based on the selected date and time (day:hour:minute:second) to a new table. Along with
        data, the following are also included on the new restored table using point in time recovery: Global secondary
        indexes (GSIs) Local secondary indexes (LSIs) Provisioned read and write capacity Encryption settings All these
        settings come from the current settings of the source table at the time of restore. You must manually set up the
        following on the restored table: Auto scaling policies IAM policies Amazon CloudWatch metrics and alarms Tags
        Stream settings Time to Live (TTL) settings Point in time recovery settings

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException InvalidRestoreTimeException; LimitExceededException;
                PointInTimeRecoveryUnavailableException; TableAlreadyExistsException; TableInUseException;
                TableNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.restore_table_to_point_in_time(x_amz_target, request_options=request_options)
        )

    def update_continuous_backups(
        self,
        x_amz_target: XAmzTargetUpdateContinuousBackupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """UpdateContinuousBackups enables or disables point in time recovery for the specified table. A successful
        UpdateContinuousBackups call returns the current ContinuousBackupsDescription. Continuous backups are ENABLED on
        all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus will be set to
        ENABLED. Once continuous backups and point in time recovery are enabled, you can restore to any point in time
        within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is typically 5 minutes
        before the current time. You can restore your table to any point in time in the last 35 days. You can set the
        RecoveryPeriodInDays to any value between 1 and 35 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ContinuousBackupsUnavailableException; TableNotFoundException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_continuous_backups(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BackupsWithRawResponse:
        return self._with_raw_response


class AsyncBackups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBackupsWithRawResponse(client, server, auth)

    async def create_backup(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a backup for an existing table. Each time you create an on-demand backup, the entire table data is
        backed up. There is no limit to the number of on-demand backups that can be taken. When you create an on-demand
        backup, a time marker of the request is cataloged, and the backup is created asynchronously, by applying all
        changes until the time of the request to the last full table snapshot. Backup requests are processed
        instantaneously and become available for restore within minutes. You can call CreateBackup at a maximum rate of
        50 times per second. All backups in DynamoDB work without consuming any provisioned throughput on the table. If
        you submit a backup request on 2018-12-14 at 14:25:00, the backup is guaranteed to contain all data committed to
        the table up to 14:24:00, and data committed after 14:26:00 will not be. The backup might contain data
        modifications made between 14:24:00 and 14:26:00. On-demand backup does not support causal consistency. Along
        with data, the following are also included on the backups: Global secondary indexes (GSIs) Local secondary
        indexes (LSIs) Streams Provisioned read and write capacity

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackupInUseException; ContinuousBackupsUnavailableException; LimitExceededException;
                TableInUseException; TableNotFoundException InternalServerError InvalidEndpointException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_backup(x_amz_target, request_options=request_options))

    async def delete_backup(
        self, x_amz_target: XAmzTargetDeleteBackupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an existing backup of a table. You can call DeleteBackup at a maximum rate of 10 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackupInUseException; BackupNotFoundException; LimitExceededException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_backup(x_amz_target, request_options=request_options))

    async def describe_backup(
        self, x_amz_target: XAmzTargetDescribeBackupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes an existing backup of a table. You can call DescribeBackup at a maximum rate of 10 times per
        second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackupNotFoundException InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_backup(x_amz_target, request_options=request_options))

    async def describe_continuous_backups(
        self,
        x_amz_target: XAmzTargetDescribeContinuousBackupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Checks the status of continuous backups and point in time recovery on the specified table. Continuous backups
        are ENABLED on all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus
        will be set to ENABLED. After continuous backups and point in time recovery are enabled, you can restore to any
        point in time within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is
        typically 5 minutes before the current time. You can restore your table to any point in time in the last 35
        days. You can set the recovery period to any value between 1 and 35 days. You can call DescribeContinuousBackups
        at a maximum rate of 10 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException TableNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_continuous_backups(x_amz_target, request_options=request_options)
        )

    async def list_backups(
        self, x_amz_target: XAmzTargetListBackupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """List DynamoDB backups that are associated with an Amazon Web Services account and weren't made with Amazon
        Web Services Backup. To list these backups for a given table, specify TableName. ListBackups returns a paginated
        list of results with at most 1 MB worth of items in a page. You can also specify a maximum number of entries to
        be returned in a page. In the request, start time is inclusive, but end time is exclusive. Note that these
        boundaries are for the time at which the original backup was requested. You can call ListBackups a maximum of
        five times per second. If you want to retrieve the complete list of backups made with Amazon Web Services
        Backup, use the Amazon Web Services Backup list API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_backups(x_amz_target, request_options=request_options))

    async def restore_table_from_backup(
        self,
        x_amz_target: XAmzTargetRestoreTableFromBackupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new table from an existing backup. Any number of users can execute up to 50 concurrent restores
        (any type of restore) in a given account. You can call RestoreTableFromBackup at a maximum rate of 10 times per
        second. You must manually set up the following on the restored table: Auto scaling policies IAM policies Amazon
        CloudWatch metrics and alarms Tags Stream settings Time to Live (TTL) settings

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackupInUseException; BackupNotFoundException; LimitExceededException;
                TableAlreadyExistsException; TableInUseException InternalServerError InvalidEndpointException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_table_from_backup(x_amz_target, request_options=request_options)
        )

    async def restore_table_to_point_in_time(
        self,
        x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Restores the specified table to the specified point in time within EarliestRestorableDateTime and
        LatestRestorableDateTime. You can restore your table to any point in time in the last 35 days. You can set the
        recovery period to any value between 1 and 35 days. Any number of users can execute up to 50 concurrent restores
        (any type of restore) in a given account. When you restore using point in time recovery, DynamoDB restores your
        table data to the state based on the selected date and time (day:hour:minute:second) to a new table. Along with
        data, the following are also included on the new restored table using point in time recovery: Global secondary
        indexes (GSIs) Local secondary indexes (LSIs) Provisioned read and write capacity Encryption settings All these
        settings come from the current settings of the source table at the time of restore. You must manually set up the
        following on the restored table: Auto scaling policies IAM policies Amazon CloudWatch metrics and alarms Tags
        Stream settings Time to Live (TTL) settings Point in time recovery settings

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException InvalidRestoreTimeException; LimitExceededException;
                PointInTimeRecoveryUnavailableException; TableAlreadyExistsException; TableInUseException;
                TableNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_table_to_point_in_time(x_amz_target, request_options=request_options)
        )

    async def update_continuous_backups(
        self,
        x_amz_target: XAmzTargetUpdateContinuousBackupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """UpdateContinuousBackups enables or disables point in time recovery for the specified table. A successful
        UpdateContinuousBackups call returns the current ContinuousBackupsDescription. Continuous backups are ENABLED on
        all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus will be set to
        ENABLED. Once continuous backups and point in time recovery are enabled, you can restore to any point in time
        within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is typically 5 minutes
        before the current time. You can restore your table to any point in time in the last 35 days. You can set the
        RecoveryPeriodInDays to any value between 1 and 35 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ContinuousBackupsUnavailableException; TableNotFoundException InternalServerError
                InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_continuous_backups(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncBackupsWithRawResponse:
        return self._with_raw_response


class BackupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_backup(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateBackupErrorBody]:
        """Creates a backup for an existing table. Each time you create an on-demand backup, the entire table data is
        backed up. There is no limit to the number of on-demand backups that can be taken. When you create an on-demand
        backup, a time marker of the request is cataloged, and the backup is created asynchronously, by applying all
        changes until the time of the request to the last full table snapshot. Backup requests are processed
        instantaneously and become available for restore within minutes. You can call CreateBackup at a maximum rate of
        50 times per second. All backups in DynamoDB work without consuming any provisioned throughput on the table. If
        you submit a backup request on 2018-12-14 at 14:25:00, the backup is guaranteed to contain all data committed to
        the table up to 14:24:00, and data committed after 14:26:00 will not be. The backup might contain data
        modifications made between 14:24:00 and 14:26:00. On-demand backup does not support causal consistency. Along
        with data, the following are also included on the backups: Global secondary indexes (GSIs) Local secondary
        indexes (LSIs) Streams Provisioned read and write capacity

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBackup"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_backup_error_mapper,
            request_options=request_options,
        )

    def delete_backup(
        self, x_amz_target: XAmzTargetDeleteBackupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBackupErrorBody]:
        """Deletes an existing backup of a table. You can call DeleteBackup at a maximum rate of 10 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBackup"),
            headers=[
                param[XAmzTargetDeleteBackupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_backup_error_mapper,
            request_options=request_options,
        )

    def describe_backup(
        self, x_amz_target: XAmzTargetDescribeBackupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBackupErrorBody]:
        """Describes an existing backup of a table. You can call DescribeBackup at a maximum rate of 10 times per
        second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeBackup"),
            headers=[
                param[XAmzTargetDescribeBackupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_backup_error_mapper,
            request_options=request_options,
        )

    def describe_continuous_backups(
        self,
        x_amz_target: XAmzTargetDescribeContinuousBackupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContinuousBackupsErrorBody]:
        """Checks the status of continuous backups and point in time recovery on the specified table. Continuous backups
        are ENABLED on all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus
        will be set to ENABLED. After continuous backups and point in time recovery are enabled, you can restore to any
        point in time within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is
        typically 5 minutes before the current time. You can restore your table to any point in time in the last 35
        days. You can set the recovery period to any value between 1 and 35 days. You can call DescribeContinuousBackups
        at a maximum rate of 10 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContinuousBackups"),
            headers=[
                param[XAmzTargetDescribeContinuousBackupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_continuous_backups_error_mapper,
            request_options=request_options,
        )

    def list_backups(
        self, x_amz_target: XAmzTargetListBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBackupsErrorBody]:
        """List DynamoDB backups that are associated with an Amazon Web Services account and weren't made with Amazon
        Web Services Backup. To list these backups for a given table, specify TableName. ListBackups returns a paginated
        list of results with at most 1 MB worth of items in a page. You can also specify a maximum number of entries to
        be returned in a page. In the request, start time is inclusive, but end time is exclusive. Note that these
        boundaries are for the time at which the original backup was requested. You can call ListBackups a maximum of
        five times per second. If you want to retrieve the complete list of backups made with Amazon Web Services
        Backup, use the Amazon Web Services Backup list API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListBackups"),
            headers=[
                param[XAmzTargetListBackupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_backups_error_mapper,
            request_options=request_options,
        )

    def restore_table_from_backup(
        self,
        x_amz_target: XAmzTargetRestoreTableFromBackupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreTableFromBackupErrorBody]:
        """Creates a new table from an existing backup. Any number of users can execute up to 50 concurrent restores
        (any type of restore) in a given account. You can call RestoreTableFromBackup at a maximum rate of 10 times per
        second. You must manually set up the following on the restored table: Auto scaling policies IAM policies Amazon
        CloudWatch metrics and alarms Tags Stream settings Time to Live (TTL) settings

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreTableFromBackup"),
            headers=[
                param[XAmzTargetRestoreTableFromBackupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=restore_table_from_backup_error_mapper,
            request_options=request_options,
        )

    def restore_table_to_point_in_time(
        self,
        x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreTableToPointInTimeErrorBody]:
        """Restores the specified table to the specified point in time within EarliestRestorableDateTime and
        LatestRestorableDateTime. You can restore your table to any point in time in the last 35 days. You can set the
        recovery period to any value between 1 and 35 days. Any number of users can execute up to 50 concurrent restores
        (any type of restore) in a given account. When you restore using point in time recovery, DynamoDB restores your
        table data to the state based on the selected date and time (day:hour:minute:second) to a new table. Along with
        data, the following are also included on the new restored table using point in time recovery: Global secondary
        indexes (GSIs) Local secondary indexes (LSIs) Provisioned read and write capacity Encryption settings All these
        settings come from the current settings of the source table at the time of restore. You must manually set up the
        following on the restored table: Auto scaling policies IAM policies Amazon CloudWatch metrics and alarms Tags
        Stream settings Time to Live (TTL) settings Point in time recovery settings

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreTableToPointInTime"),
            headers=[
                param[XAmzTargetRestoreTableToPointInTimeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=restore_table_to_point_in_time_error_mapper,
            request_options=request_options,
        )

    def update_continuous_backups(
        self,
        x_amz_target: XAmzTargetUpdateContinuousBackupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContinuousBackupsErrorBody]:
        """UpdateContinuousBackups enables or disables point in time recovery for the specified table. A successful
        UpdateContinuousBackups call returns the current ContinuousBackupsDescription. Continuous backups are ENABLED on
        all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus will be set to
        ENABLED. Once continuous backups and point in time recovery are enabled, you can restore to any point in time
        within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is typically 5 minutes
        before the current time. You can restore your table to any point in time in the last 35 days. You can set the
        RecoveryPeriodInDays to any value between 1 and 35 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContinuousBackups"),
            headers=[
                param[XAmzTargetUpdateContinuousBackupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_continuous_backups_error_mapper,
            request_options=request_options,
        )


class AsyncBackupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_backup(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateBackupErrorBody]:
        """Creates a backup for an existing table. Each time you create an on-demand backup, the entire table data is
        backed up. There is no limit to the number of on-demand backups that can be taken. When you create an on-demand
        backup, a time marker of the request is cataloged, and the backup is created asynchronously, by applying all
        changes until the time of the request to the last full table snapshot. Backup requests are processed
        instantaneously and become available for restore within minutes. You can call CreateBackup at a maximum rate of
        50 times per second. All backups in DynamoDB work without consuming any provisioned throughput on the table. If
        you submit a backup request on 2018-12-14 at 14:25:00, the backup is guaranteed to contain all data committed to
        the table up to 14:24:00, and data committed after 14:26:00 will not be. The backup might contain data
        modifications made between 14:24:00 and 14:26:00. On-demand backup does not support causal consistency. Along
        with data, the following are also included on the backups: Global secondary indexes (GSIs) Local secondary
        indexes (LSIs) Streams Provisioned read and write capacity

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBackup"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_backup_error_mapper,
            request_options=request_options,
        )

    async def delete_backup(
        self, x_amz_target: XAmzTargetDeleteBackupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBackupErrorBody]:
        """Deletes an existing backup of a table. You can call DeleteBackup at a maximum rate of 10 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBackup"),
            headers=[
                param[XAmzTargetDeleteBackupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_backup_error_mapper,
            request_options=request_options,
        )

    async def describe_backup(
        self, x_amz_target: XAmzTargetDescribeBackupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBackupErrorBody]:
        """Describes an existing backup of a table. You can call DescribeBackup at a maximum rate of 10 times per
        second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeBackup"),
            headers=[
                param[XAmzTargetDescribeBackupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_backup_error_mapper,
            request_options=request_options,
        )

    async def describe_continuous_backups(
        self,
        x_amz_target: XAmzTargetDescribeContinuousBackupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContinuousBackupsErrorBody]:
        """Checks the status of continuous backups and point in time recovery on the specified table. Continuous backups
        are ENABLED on all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus
        will be set to ENABLED. After continuous backups and point in time recovery are enabled, you can restore to any
        point in time within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is
        typically 5 minutes before the current time. You can restore your table to any point in time in the last 35
        days. You can set the recovery period to any value between 1 and 35 days. You can call DescribeContinuousBackups
        at a maximum rate of 10 times per second.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContinuousBackups"),
            headers=[
                param[XAmzTargetDescribeContinuousBackupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_continuous_backups_error_mapper,
            request_options=request_options,
        )

    async def list_backups(
        self, x_amz_target: XAmzTargetListBackupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBackupsErrorBody]:
        """List DynamoDB backups that are associated with an Amazon Web Services account and weren't made with Amazon
        Web Services Backup. To list these backups for a given table, specify TableName. ListBackups returns a paginated
        list of results with at most 1 MB worth of items in a page. You can also specify a maximum number of entries to
        be returned in a page. In the request, start time is inclusive, but end time is exclusive. Note that these
        boundaries are for the time at which the original backup was requested. You can call ListBackups a maximum of
        five times per second. If you want to retrieve the complete list of backups made with Amazon Web Services
        Backup, use the Amazon Web Services Backup list API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListBackups"),
            headers=[
                param[XAmzTargetListBackupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_backups_error_mapper,
            request_options=request_options,
        )

    async def restore_table_from_backup(
        self,
        x_amz_target: XAmzTargetRestoreTableFromBackupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreTableFromBackupErrorBody]:
        """Creates a new table from an existing backup. Any number of users can execute up to 50 concurrent restores
        (any type of restore) in a given account. You can call RestoreTableFromBackup at a maximum rate of 10 times per
        second. You must manually set up the following on the restored table: Auto scaling policies IAM policies Amazon
        CloudWatch metrics and alarms Tags Stream settings Time to Live (TTL) settings

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreTableFromBackup"),
            headers=[
                param[XAmzTargetRestoreTableFromBackupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=restore_table_from_backup_error_mapper,
            request_options=request_options,
        )

    async def restore_table_to_point_in_time(
        self,
        x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreTableToPointInTimeErrorBody]:
        """Restores the specified table to the specified point in time within EarliestRestorableDateTime and
        LatestRestorableDateTime. You can restore your table to any point in time in the last 35 days. You can set the
        recovery period to any value between 1 and 35 days. Any number of users can execute up to 50 concurrent restores
        (any type of restore) in a given account. When you restore using point in time recovery, DynamoDB restores your
        table data to the state based on the selected date and time (day:hour:minute:second) to a new table. Along with
        data, the following are also included on the new restored table using point in time recovery: Global secondary
        indexes (GSIs) Local secondary indexes (LSIs) Provisioned read and write capacity Encryption settings All these
        settings come from the current settings of the source table at the time of restore. You must manually set up the
        following on the restored table: Auto scaling policies IAM policies Amazon CloudWatch metrics and alarms Tags
        Stream settings Time to Live (TTL) settings Point in time recovery settings

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreTableToPointInTime"),
            headers=[
                param[XAmzTargetRestoreTableToPointInTimeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=restore_table_to_point_in_time_error_mapper,
            request_options=request_options,
        )

    async def update_continuous_backups(
        self,
        x_amz_target: XAmzTargetUpdateContinuousBackupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContinuousBackupsErrorBody]:
        """UpdateContinuousBackups enables or disables point in time recovery for the specified table. A successful
        UpdateContinuousBackups call returns the current ContinuousBackupsDescription. Continuous backups are ENABLED on
        all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus will be set to
        ENABLED. Once continuous backups and point in time recovery are enabled, you can restore to any point in time
        within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is typically 5 minutes
        before the current time. You can restore your table to any point in time in the last 35 days. You can set the
        RecoveryPeriodInDays to any value between 1 and 35 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContinuousBackups"),
            headers=[
                param[XAmzTargetUpdateContinuousBackupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_continuous_backups_error_mapper,
            request_options=request_options,
        )

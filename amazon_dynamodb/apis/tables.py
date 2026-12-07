from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.create_table_error import CreateTableErrorBody, create_table_error_mapper
from ..errors.delete_table_error import DeleteTableErrorBody, delete_table_error_mapper
from ..errors.describe_limits_error import DescribeLimitsErrorBody, describe_limits_error_mapper
from ..errors.describe_table_error import DescribeTableErrorBody, describe_table_error_mapper
from ..errors.describe_table_replica_auto_scaling_error import (
    DescribeTableReplicaAutoScalingErrorBody,
    describe_table_replica_auto_scaling_error_mapper,
)
from ..errors.export_table_to_point_in_time2_error import (
    ExportTableToPointInTime2ErrorBody,
    export_table_to_point_in_time2_error_mapper,
)
from ..errors.import_table2_error import ImportTable2ErrorBody, import_table2_error_mapper
from ..errors.list_tables_error import ListTablesErrorBody, list_tables_error_mapper
from ..errors.restore_table_from_backup2_error import (
    RestoreTableFromBackup2ErrorBody,
    restore_table_from_backup2_error_mapper,
)
from ..errors.restore_table_to_point_in_time2_error import (
    RestoreTableToPointInTime2ErrorBody,
    restore_table_to_point_in_time2_error_mapper,
)
from ..errors.update_table_error import UpdateTableErrorBody, update_table_error_mapper
from ..errors.update_table_replica_auto_scaling_error import (
    UpdateTableReplicaAutoScalingErrorBody,
    update_table_replica_auto_scaling_error_mapper,
)
from ..models.enums.x_amz_target_amazon_dynamo_db_tables_api import XAmzTargetAmazonDynamoDbTablesApiOrStr
from ..models.enums.x_amz_target_delete_table import XAmzTargetDeleteTableOrStr
from ..models.enums.x_amz_target_describe_endpoints import XAmzTargetDescribeEndpointsOrStr
from ..models.enums.x_amz_target_describe_limits import XAmzTargetDescribeLimitsOrStr
from ..models.enums.x_amz_target_describe_table import XAmzTargetDescribeTableOrStr
from ..models.enums.x_amz_target_describe_table_replica_auto_scaling import (
    XAmzTargetDescribeTableReplicaAutoScalingOrStr,
)
from ..models.enums.x_amz_target_export_table_to_point_in_time import XAmzTargetExportTableToPointInTimeOrStr
from ..models.enums.x_amz_target_import_table import XAmzTargetImportTableOrStr
from ..models.enums.x_amz_target_list_tables import XAmzTargetListTablesOrStr
from ..models.enums.x_amz_target_restore_table_from_backup import XAmzTargetRestoreTableFromBackupOrStr
from ..models.enums.x_amz_target_restore_table_to_point_in_time import XAmzTargetRestoreTableToPointInTimeOrStr
from ..models.enums.x_amz_target_update_table import XAmzTargetUpdateTableOrStr
from ..models.enums.x_amz_target_update_table_replica_auto_scaling import XAmzTargetUpdateTableReplicaAutoScalingOrStr
from ..server.server import Server


class Tables:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TablesWithRawResponse(client, server, auth)

    def create_table(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbTablesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The CreateTable operation adds a new table to your account. In an Amazon Web Services account, table names
        must be unique within each Region. That is, you can have two tables with same name if you create the tables in
        different Regions. CreateTable is an asynchronous operation. Upon receiving a CreateTable request, DynamoDB
        immediately returns a response with a TableStatus of CREATING. After the table is created, DynamoDB sets the
        TableStatus to ACTIVE. You can perform read and write operations only on an ACTIVE table. You can optionally
        define secondary indexes on the new table, as part of the CreateTable operation. If you want to create multiple
        tables with secondary indexes on them, you must create the tables sequentially. Only one table with secondary
        indexes can be in the CREATING state at any given time. You can use the DescribeTable action to check the table
        status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_table(x_amz_target, request_options=request_options))

    def delete_table(
        self, x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The DeleteTable operation deletes a table and all of its items. After a DeleteTable request, the specified
        table is in the DELETING state until DynamoDB completes the deletion. If the table is in the ACTIVE state, you
        can delete it. If a table is in CREATING or UPDATING states, then DynamoDB returns a ResourceInUseException. If
        the specified table does not exist, DynamoDB returns a ResourceNotFoundException. If table is already in the
        DELETING state, no error is returned. DynamoDB might continue to accept data read and write operations, such as
        GetItem and PutItem, on a table in the DELETING state until the table deletion is complete. For the full list of
        table states, see TableStatus. When you delete a table, any indexes on that table are also deleted. If you have
        DynamoDB Streams enabled on the table, then the corresponding stream on that table goes into the DISABLED state,
        and the stream is automatically deleted after 24 hours. Use the DescribeTable action to check the status of the
        table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_table(x_amz_target, request_options=request_options))

    def describe_endpoints(
        self, x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the regional endpoint information. For more information on policy permissions, please see
        Internetwork traffic privacy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_endpoints(x_amz_target, request_options=request_options))

    def describe_limits(
        self, x_amz_target: XAmzTargetDescribeLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the current provisioned-capacity quotas for your Amazon Web Services account in a Region, both for
        the Region as a whole and for any one DynamoDB table that you create there. When you establish an Amazon Web
        Services account, the account has initial quotas on the maximum read capacity units and write capacity units
        that you can provision across all of your DynamoDB tables in a given Region. Also, there are per-table quotas
        that apply when you create a table there. For more information, see Service, Account, and Table Quotas page in
        the Amazon DynamoDB Developer Guide. Although you can increase these quotas by filing a case at Amazon Web
        Services Support Center, obtaining the increase is not instantaneous. The DescribeLimits action lets you write
        code to compare the capacity you are currently using to those quotas imposed by your account so that you have
        enough time to apply for an increase before you hit a quota. For example, you could use one of the Amazon Web
        Services SDKs to do the following: Call DescribeLimits for a particular Region to obtain your current account
        quotas on provisioned capacity there. Create a variable to hold the aggregate read capacity units provisio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_limits(x_amz_target, request_options=request_options))

    def describe_table(
        self, x_amz_target: XAmzTargetDescribeTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the table, including the current status of the table, when it was created, the
        primary key schema, and any indexes on the table. If you issue a DescribeTable request immediately after a
        CreateTable request, DynamoDB might return a ResourceNotFoundException. This is because DescribeTable uses an
        eventually consistent query, and the metadata for your table might not be available at that moment. Wait for a
        few seconds, and then try the DescribeTable request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_table(x_amz_target, request_options=request_options))

    def describe_table_replica_auto_scaling(
        self,
        x_amz_target: XAmzTargetDescribeTableReplicaAutoScalingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes auto scaling settings across replicas of the global table at once.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_table_replica_auto_scaling(x_amz_target, request_options=request_options)
        )

    def export_table_to_point_in_time2(
        self,
        x_amz_target: XAmzTargetExportTableToPointInTimeOrStr,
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
            self._with_raw_response.export_table_to_point_in_time2(x_amz_target, request_options=request_options)
        )

    def import_table2(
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
        return unwrap(self._with_raw_response.import_table2(x_amz_target, request_options=request_options))

    def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of table names associated with the current account and endpoint. The output from ListTables
        is paginated, with each page returning a maximum of 100 table names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tables(x_amz_target, request_options=request_options))

    def restore_table_from_backup2(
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
        return unwrap(self._with_raw_response.restore_table_from_backup2(x_amz_target, request_options=request_options))

    def restore_table_to_point_in_time2(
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
            self._with_raw_response.restore_table_to_point_in_time2(x_amz_target, request_options=request_options)
        )

    def update_table(
        self, x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the provisioned throughput settings, global secondary indexes, DynamoDB Streams settings, or global
        table replica settings for a given table. You can only perform one of the following operations at once: Modify
        the provisioned throughput settings of the table. Remove a global secondary index from the table. Create a new
        global secondary index on the table. After the index begins backfilling, you can use UpdateTable to perform
        other operations. Enable or disable disassociation protection for the local global table replica. Disassociate
        the local global table replica and keep it as a standalone regional table. The Disassociate action must be the
        only replica update in the request. If the request includes any other update, UpdateTable fails with a
        ValidationException and the disassociation does not start. UpdateTable is an asynchronous operation; while it's
        executing, the table status changes from ACTIVE to UPDATING. While it's UPDATING, you can't issue another
        UpdateTable request. Use DescribeTable to monitor the table's status. To use this operation to disassociate a
        local replica, you must have the dynamodb:UpdateTable and dynamodb:DisassociateTableReplica IAM permissions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_table(x_amz_target, request_options=request_options))

    def update_table_replica_auto_scaling(
        self,
        x_amz_target: XAmzTargetUpdateTableReplicaAutoScalingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates auto scaling settings on your global tables at once.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError LimitExceededException; ResourceInUseException; ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_table_replica_auto_scaling(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TablesWithRawResponse:
        return self._with_raw_response


class AsyncTables:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTablesWithRawResponse(client, server, auth)

    async def create_table(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbTablesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The CreateTable operation adds a new table to your account. In an Amazon Web Services account, table names
        must be unique within each Region. That is, you can have two tables with same name if you create the tables in
        different Regions. CreateTable is an asynchronous operation. Upon receiving a CreateTable request, DynamoDB
        immediately returns a response with a TableStatus of CREATING. After the table is created, DynamoDB sets the
        TableStatus to ACTIVE. You can perform read and write operations only on an ACTIVE table. You can optionally
        define secondary indexes on the new table, as part of the CreateTable operation. If you want to create multiple
        tables with secondary indexes on them, you must create the tables sequentially. Only one table with secondary
        indexes can be in the CREATING state at any given time. You can use the DescribeTable action to check the table
        status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_table(x_amz_target, request_options=request_options))

    async def delete_table(
        self, x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The DeleteTable operation deletes a table and all of its items. After a DeleteTable request, the specified
        table is in the DELETING state until DynamoDB completes the deletion. If the table is in the ACTIVE state, you
        can delete it. If a table is in CREATING or UPDATING states, then DynamoDB returns a ResourceInUseException. If
        the specified table does not exist, DynamoDB returns a ResourceNotFoundException. If table is already in the
        DELETING state, no error is returned. DynamoDB might continue to accept data read and write operations, such as
        GetItem and PutItem, on a table in the DELETING state until the table deletion is complete. For the full list of
        table states, see TableStatus. When you delete a table, any indexes on that table are also deleted. If you have
        DynamoDB Streams enabled on the table, then the corresponding stream on that table goes into the DISABLED state,
        and the stream is automatically deleted after 24 hours. Use the DescribeTable action to check the status of the
        table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_table(x_amz_target, request_options=request_options))

    async def describe_endpoints(
        self,
        x_amz_target: XAmzTargetDescribeEndpointsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the regional endpoint information. For more information on policy permissions, please see
        Internetwork traffic privacy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_endpoints(x_amz_target, request_options=request_options))

    async def describe_limits(
        self, x_amz_target: XAmzTargetDescribeLimitsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the current provisioned-capacity quotas for your Amazon Web Services account in a Region, both for
        the Region as a whole and for any one DynamoDB table that you create there. When you establish an Amazon Web
        Services account, the account has initial quotas on the maximum read capacity units and write capacity units
        that you can provision across all of your DynamoDB tables in a given Region. Also, there are per-table quotas
        that apply when you create a table there. For more information, see Service, Account, and Table Quotas page in
        the Amazon DynamoDB Developer Guide. Although you can increase these quotas by filing a case at Amazon Web
        Services Support Center, obtaining the increase is not instantaneous. The DescribeLimits action lets you write
        code to compare the capacity you are currently using to those quotas imposed by your account so that you have
        enough time to apply for an increase before you hit a quota. For example, you could use one of the Amazon Web
        Services SDKs to do the following: Call DescribeLimits for a particular Region to obtain your current account
        quotas on provisioned capacity there. Create a variable to hold the aggregate read capacity units provisio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_limits(x_amz_target, request_options=request_options))

    async def describe_table(
        self, x_amz_target: XAmzTargetDescribeTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the table, including the current status of the table, when it was created, the
        primary key schema, and any indexes on the table. If you issue a DescribeTable request immediately after a
        CreateTable request, DynamoDB might return a ResourceNotFoundException. This is because DescribeTable uses an
        eventually consistent query, and the metadata for your table might not be available at that moment. Wait for a
        few seconds, and then try the DescribeTable request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_table(x_amz_target, request_options=request_options))

    async def describe_table_replica_auto_scaling(
        self,
        x_amz_target: XAmzTargetDescribeTableReplicaAutoScalingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes auto scaling settings across replicas of the global table at once.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_table_replica_auto_scaling(
                x_amz_target, request_options=request_options
            ),
        )

    async def export_table_to_point_in_time2(
        self,
        x_amz_target: XAmzTargetExportTableToPointInTimeOrStr,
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
            await self._with_raw_response.export_table_to_point_in_time2(x_amz_target, request_options=request_options)
        )

    async def import_table2(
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
        return unwrap(await self._with_raw_response.import_table2(x_amz_target, request_options=request_options))

    async def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of table names associated with the current account and endpoint. The output from ListTables
        is paginated, with each page returning a maximum of 100 table names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tables(x_amz_target, request_options=request_options))

    async def restore_table_from_backup2(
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
            await self._with_raw_response.restore_table_from_backup2(x_amz_target, request_options=request_options)
        )

    async def restore_table_to_point_in_time2(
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
            await self._with_raw_response.restore_table_to_point_in_time2(x_amz_target, request_options=request_options)
        )

    async def update_table(
        self, x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the provisioned throughput settings, global secondary indexes, DynamoDB Streams settings, or global
        table replica settings for a given table. You can only perform one of the following operations at once: Modify
        the provisioned throughput settings of the table. Remove a global secondary index from the table. Create a new
        global secondary index on the table. After the index begins backfilling, you can use UpdateTable to perform
        other operations. Enable or disable disassociation protection for the local global table replica. Disassociate
        the local global table replica and keep it as a standalone regional table. The Disassociate action must be the
        only replica update in the request. If the request includes any other update, UpdateTable fails with a
        ValidationException and the disassociation does not start. UpdateTable is an asynchronous operation; while it's
        executing, the table status changes from ACTIVE to UPDATING. While it's UPDATING, you can't issue another
        UpdateTable request. Use DescribeTable to monitor the table's status. To use this operation to disassociate a
        local replica, you must have the dynamodb:UpdateTable and dynamodb:DisassociateTableReplica IAM permissions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidEndpointException LimitExceededException; ResourceInUseException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_table(x_amz_target, request_options=request_options))

    async def update_table_replica_auto_scaling(
        self,
        x_amz_target: XAmzTargetUpdateTableReplicaAutoScalingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates auto scaling settings on your global tables at once.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError LimitExceededException; ResourceInUseException; ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_table_replica_auto_scaling(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTablesWithRawResponse:
        return self._with_raw_response


class TablesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_table(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbTablesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTableErrorBody]:
        """The CreateTable operation adds a new table to your account. In an Amazon Web Services account, table names
        must be unique within each Region. That is, you can have two tables with same name if you create the tables in
        different Regions. CreateTable is an asynchronous operation. Upon receiving a CreateTable request, DynamoDB
        immediately returns a response with a TableStatus of CREATING. After the table is created, DynamoDB sets the
        TableStatus to ACTIVE. You can perform read and write operations only on an ACTIVE table. You can optionally
        define secondary indexes on the new table, as part of the CreateTable operation. If you want to create multiple
        tables with secondary indexes on them, you must create the tables sequentially. Only one table with secondary
        indexes can be in the CREATING state at any given time. You can use the DescribeTable action to check the table
        status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTable"),
            headers=[
                param[XAmzTargetAmazonDynamoDbTablesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_table_error_mapper,
            request_options=request_options,
        )

    def delete_table(
        self, x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTableErrorBody]:
        """The DeleteTable operation deletes a table and all of its items. After a DeleteTable request, the specified
        table is in the DELETING state until DynamoDB completes the deletion. If the table is in the ACTIVE state, you
        can delete it. If a table is in CREATING or UPDATING states, then DynamoDB returns a ResourceInUseException. If
        the specified table does not exist, DynamoDB returns a ResourceNotFoundException. If table is already in the
        DELETING state, no error is returned. DynamoDB might continue to accept data read and write operations, such as
        GetItem and PutItem, on a table in the DELETING state until the table deletion is complete. For the full list of
        table states, see TableStatus. When you delete a table, any indexes on that table are also deleted. If you have
        DynamoDB Streams enabled on the table, then the corresponding stream on that table goes into the DISABLED state,
        and the stream is automatically deleted after 24 hours. Use the DescribeTable action to check the status of the
        table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTable"),
            headers=[
                param[XAmzTargetDeleteTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_table_error_mapper,
            request_options=request_options,
        )

    def describe_endpoints(
        self, x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Returns the regional endpoint information. For more information on policy permissions, please see
        Internetwork traffic privacy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpoints"),
            headers=[
                param[XAmzTargetDescribeEndpointsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_limits(
        self, x_amz_target: XAmzTargetDescribeLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLimitsErrorBody]:
        """Returns the current provisioned-capacity quotas for your Amazon Web Services account in a Region, both for
        the Region as a whole and for any one DynamoDB table that you create there. When you establish an Amazon Web
        Services account, the account has initial quotas on the maximum read capacity units and write capacity units
        that you can provision across all of your DynamoDB tables in a given Region. Also, there are per-table quotas
        that apply when you create a table there. For more information, see Service, Account, and Table Quotas page in
        the Amazon DynamoDB Developer Guide. Although you can increase these quotas by filing a case at Amazon Web
        Services Support Center, obtaining the increase is not instantaneous. The DescribeLimits action lets you write
        code to compare the capacity you are currently using to those quotas imposed by your account so that you have
        enough time to apply for an increase before you hit a quota. For example, you could use one of the Amazon Web
        Services SDKs to do the following: Call DescribeLimits for a particular Region to obtain your current account
        quotas on provisioned capacity there. Create a variable to hold the aggregate read capacity units provisio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLimits"),
            headers=[
                param[XAmzTargetDescribeLimitsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_limits_error_mapper,
            request_options=request_options,
        )

    def describe_table(
        self, x_amz_target: XAmzTargetDescribeTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTableErrorBody]:
        """Returns information about the table, including the current status of the table, when it was created, the
        primary key schema, and any indexes on the table. If you issue a DescribeTable request immediately after a
        CreateTable request, DynamoDB might return a ResourceNotFoundException. This is because DescribeTable uses an
        eventually consistent query, and the metadata for your table might not be available at that moment. Wait for a
        few seconds, and then try the DescribeTable request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTable"),
            headers=[
                param[XAmzTargetDescribeTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_table_error_mapper,
            request_options=request_options,
        )

    def describe_table_replica_auto_scaling(
        self,
        x_amz_target: XAmzTargetDescribeTableReplicaAutoScalingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTableReplicaAutoScalingErrorBody]:
        """Describes auto scaling settings across replicas of the global table at once.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTableReplicaAutoScaling"),
            headers=[
                param[XAmzTargetDescribeTableReplicaAutoScalingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_table_replica_auto_scaling_error_mapper,
            request_options=request_options,
        )

    def export_table_to_point_in_time2(
        self,
        x_amz_target: XAmzTargetExportTableToPointInTimeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportTableToPointInTime2ErrorBody]:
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
                param[XAmzTargetExportTableToPointInTimeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=export_table_to_point_in_time2_error_mapper,
            request_options=request_options,
        )

    def import_table2(
        self, x_amz_target: XAmzTargetImportTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportTable2ErrorBody]:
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
            error_mapper=import_table2_error_mapper,
            request_options=request_options,
        )

    def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTablesErrorBody]:
        """Returns an array of table names associated with the current account and endpoint. The output from ListTables
        is paginated, with each page returning a maximum of 100 table names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTables"),
            headers=[
                param[XAmzTargetListTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tables_error_mapper,
            request_options=request_options,
        )

    def restore_table_from_backup2(
        self,
        x_amz_target: XAmzTargetRestoreTableFromBackupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreTableFromBackup2ErrorBody]:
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
            error_mapper=restore_table_from_backup2_error_mapper,
            request_options=request_options,
        )

    def restore_table_to_point_in_time2(
        self,
        x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreTableToPointInTime2ErrorBody]:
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
            error_mapper=restore_table_to_point_in_time2_error_mapper,
            request_options=request_options,
        )

    def update_table(
        self, x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTableErrorBody]:
        """Modifies the provisioned throughput settings, global secondary indexes, DynamoDB Streams settings, or global
        table replica settings for a given table. You can only perform one of the following operations at once: Modify
        the provisioned throughput settings of the table. Remove a global secondary index from the table. Create a new
        global secondary index on the table. After the index begins backfilling, you can use UpdateTable to perform
        other operations. Enable or disable disassociation protection for the local global table replica. Disassociate
        the local global table replica and keep it as a standalone regional table. The Disassociate action must be the
        only replica update in the request. If the request includes any other update, UpdateTable fails with a
        ValidationException and the disassociation does not start. UpdateTable is an asynchronous operation; while it's
        executing, the table status changes from ACTIVE to UPDATING. While it's UPDATING, you can't issue another
        UpdateTable request. Use DescribeTable to monitor the table's status. To use this operation to disassociate a
        local replica, you must have the dynamodb:UpdateTable and dynamodb:DisassociateTableReplica IAM permissions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTable"),
            headers=[
                param[XAmzTargetUpdateTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_table_error_mapper,
            request_options=request_options,
        )

    def update_table_replica_auto_scaling(
        self,
        x_amz_target: XAmzTargetUpdateTableReplicaAutoScalingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTableReplicaAutoScalingErrorBody]:
        """Updates auto scaling settings on your global tables at once.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTableReplicaAutoScaling"),
            headers=[
                param[XAmzTargetUpdateTableReplicaAutoScalingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_table_replica_auto_scaling_error_mapper,
            request_options=request_options,
        )


class AsyncTablesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_table(
        self,
        x_amz_target: XAmzTargetAmazonDynamoDbTablesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTableErrorBody]:
        """The CreateTable operation adds a new table to your account. In an Amazon Web Services account, table names
        must be unique within each Region. That is, you can have two tables with same name if you create the tables in
        different Regions. CreateTable is an asynchronous operation. Upon receiving a CreateTable request, DynamoDB
        immediately returns a response with a TableStatus of CREATING. After the table is created, DynamoDB sets the
        TableStatus to ACTIVE. You can perform read and write operations only on an ACTIVE table. You can optionally
        define secondary indexes on the new table, as part of the CreateTable operation. If you want to create multiple
        tables with secondary indexes on them, you must create the tables sequentially. Only one table with secondary
        indexes can be in the CREATING state at any given time. You can use the DescribeTable action to check the table
        status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTable"),
            headers=[
                param[XAmzTargetAmazonDynamoDbTablesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_table_error_mapper,
            request_options=request_options,
        )

    async def delete_table(
        self, x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTableErrorBody]:
        """The DeleteTable operation deletes a table and all of its items. After a DeleteTable request, the specified
        table is in the DELETING state until DynamoDB completes the deletion. If the table is in the ACTIVE state, you
        can delete it. If a table is in CREATING or UPDATING states, then DynamoDB returns a ResourceInUseException. If
        the specified table does not exist, DynamoDB returns a ResourceNotFoundException. If table is already in the
        DELETING state, no error is returned. DynamoDB might continue to accept data read and write operations, such as
        GetItem and PutItem, on a table in the DELETING state until the table deletion is complete. For the full list of
        table states, see TableStatus. When you delete a table, any indexes on that table are also deleted. If you have
        DynamoDB Streams enabled on the table, then the corresponding stream on that table goes into the DISABLED state,
        and the stream is automatically deleted after 24 hours. Use the DescribeTable action to check the status of the
        table.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTable"),
            headers=[
                param[XAmzTargetDeleteTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_table_error_mapper,
            request_options=request_options,
        )

    async def describe_endpoints(
        self,
        x_amz_target: XAmzTargetDescribeEndpointsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the regional endpoint information. For more information on policy permissions, please see
        Internetwork traffic privacy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEndpoints"),
            headers=[
                param[XAmzTargetDescribeEndpointsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_limits(
        self, x_amz_target: XAmzTargetDescribeLimitsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLimitsErrorBody]:
        """Returns the current provisioned-capacity quotas for your Amazon Web Services account in a Region, both for
        the Region as a whole and for any one DynamoDB table that you create there. When you establish an Amazon Web
        Services account, the account has initial quotas on the maximum read capacity units and write capacity units
        that you can provision across all of your DynamoDB tables in a given Region. Also, there are per-table quotas
        that apply when you create a table there. For more information, see Service, Account, and Table Quotas page in
        the Amazon DynamoDB Developer Guide. Although you can increase these quotas by filing a case at Amazon Web
        Services Support Center, obtaining the increase is not instantaneous. The DescribeLimits action lets you write
        code to compare the capacity you are currently using to those quotas imposed by your account so that you have
        enough time to apply for an increase before you hit a quota. For example, you could use one of the Amazon Web
        Services SDKs to do the following: Call DescribeLimits for a particular Region to obtain your current account
        quotas on provisioned capacity there. Create a variable to hold the aggregate read capacity units provisio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLimits"),
            headers=[
                param[XAmzTargetDescribeLimitsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_limits_error_mapper,
            request_options=request_options,
        )

    async def describe_table(
        self, x_amz_target: XAmzTargetDescribeTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTableErrorBody]:
        """Returns information about the table, including the current status of the table, when it was created, the
        primary key schema, and any indexes on the table. If you issue a DescribeTable request immediately after a
        CreateTable request, DynamoDB might return a ResourceNotFoundException. This is because DescribeTable uses an
        eventually consistent query, and the metadata for your table might not be available at that moment. Wait for a
        few seconds, and then try the DescribeTable request again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTable"),
            headers=[
                param[XAmzTargetDescribeTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_table_error_mapper,
            request_options=request_options,
        )

    async def describe_table_replica_auto_scaling(
        self,
        x_amz_target: XAmzTargetDescribeTableReplicaAutoScalingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTableReplicaAutoScalingErrorBody]:
        """Describes auto scaling settings across replicas of the global table at once.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTableReplicaAutoScaling"),
            headers=[
                param[XAmzTargetDescribeTableReplicaAutoScalingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_table_replica_auto_scaling_error_mapper,
            request_options=request_options,
        )

    async def export_table_to_point_in_time2(
        self,
        x_amz_target: XAmzTargetExportTableToPointInTimeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExportTableToPointInTime2ErrorBody]:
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
                param[XAmzTargetExportTableToPointInTimeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=export_table_to_point_in_time2_error_mapper,
            request_options=request_options,
        )

    async def import_table2(
        self, x_amz_target: XAmzTargetImportTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportTable2ErrorBody]:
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
            error_mapper=import_table2_error_mapper,
            request_options=request_options,
        )

    async def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTablesErrorBody]:
        """Returns an array of table names associated with the current account and endpoint. The output from ListTables
        is paginated, with each page returning a maximum of 100 table names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTables"),
            headers=[
                param[XAmzTargetListTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tables_error_mapper,
            request_options=request_options,
        )

    async def restore_table_from_backup2(
        self,
        x_amz_target: XAmzTargetRestoreTableFromBackupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreTableFromBackup2ErrorBody]:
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
            error_mapper=restore_table_from_backup2_error_mapper,
            request_options=request_options,
        )

    async def restore_table_to_point_in_time2(
        self,
        x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreTableToPointInTime2ErrorBody]:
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
            error_mapper=restore_table_to_point_in_time2_error_mapper,
            request_options=request_options,
        )

    async def update_table(
        self, x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTableErrorBody]:
        """Modifies the provisioned throughput settings, global secondary indexes, DynamoDB Streams settings, or global
        table replica settings for a given table. You can only perform one of the following operations at once: Modify
        the provisioned throughput settings of the table. Remove a global secondary index from the table. Create a new
        global secondary index on the table. After the index begins backfilling, you can use UpdateTable to perform
        other operations. Enable or disable disassociation protection for the local global table replica. Disassociate
        the local global table replica and keep it as a standalone regional table. The Disassociate action must be the
        only replica update in the request. If the request includes any other update, UpdateTable fails with a
        ValidationException and the disassociation does not start. UpdateTable is an asynchronous operation; while it's
        executing, the table status changes from ACTIVE to UPDATING. While it's UPDATING, you can't issue another
        UpdateTable request. Use DescribeTable to monitor the table's status. To use this operation to disassociate a
        local replica, you must have the dynamodb:UpdateTable and dynamodb:DisassociateTableReplica IAM permissions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTable"),
            headers=[
                param[XAmzTargetUpdateTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_table_error_mapper,
            request_options=request_options,
        )

    async def update_table_replica_auto_scaling(
        self,
        x_amz_target: XAmzTargetUpdateTableReplicaAutoScalingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTableReplicaAutoScalingErrorBody]:
        """Updates auto scaling settings on your global tables at once.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTableReplicaAutoScaling"),
            headers=[
                param[XAmzTargetUpdateTableReplicaAutoScalingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_table_replica_auto_scaling_error_mapper,
            request_options=request_options,
        )

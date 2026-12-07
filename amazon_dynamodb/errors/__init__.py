from .batch_execute_statement_error import BatchExecuteStatementErrorBody, batch_execute_statement_error_mapper
from .batch_get_item2_error import BatchGetItem2ErrorBody, batch_get_item2_error_mapper
from .batch_get_item_error import BatchGetItemErrorBody, batch_get_item_error_mapper
from .batch_write_item_error import BatchWriteItemErrorBody, batch_write_item_error_mapper
from .cancel_bulk_operation_error import CancelBulkOperationErrorBody, cancel_bulk_operation_error_mapper
from .create_backup_error import CreateBackupErrorBody, create_backup_error_mapper
from .create_cluster_error import CreateClusterErrorBody, create_cluster_error_mapper
from .create_global_table_error import CreateGlobalTableErrorBody, create_global_table_error_mapper
from .create_parameter_group_error import CreateParameterGroupErrorBody, create_parameter_group_error_mapper
from .create_subnet_group_error import CreateSubnetGroupErrorBody, create_subnet_group_error_mapper
from .create_table_error import CreateTableErrorBody, create_table_error_mapper
from .decrease_replication_factor2_error import (
    DecreaseReplicationFactor2ErrorBody,
    decrease_replication_factor2_error_mapper,
)
from .decrease_replication_factor_error import (
    DecreaseReplicationFactorErrorBody,
    decrease_replication_factor_error_mapper,
)
from .delete_backup_error import DeleteBackupErrorBody, delete_backup_error_mapper
from .delete_cluster_error import DeleteClusterErrorBody, delete_cluster_error_mapper
from .delete_item_error import DeleteItemErrorBody, delete_item_error_mapper
from .delete_parameter_group_error import DeleteParameterGroupErrorBody, delete_parameter_group_error_mapper
from .delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from .delete_subnet_group_error import DeleteSubnetGroupErrorBody, delete_subnet_group_error_mapper
from .delete_table_error import DeleteTableErrorBody, delete_table_error_mapper
from .describe_backup_error import DescribeBackupErrorBody, describe_backup_error_mapper
from .describe_bulk_operation_error import DescribeBulkOperationErrorBody, describe_bulk_operation_error_mapper
from .describe_clusters_error import DescribeClustersErrorBody, describe_clusters_error_mapper
from .describe_continuous_backups_error import (
    DescribeContinuousBackupsErrorBody,
    describe_continuous_backups_error_mapper,
)
from .describe_contributor_insights_error import (
    DescribeContributorInsightsErrorBody,
    describe_contributor_insights_error_mapper,
)
from .describe_default_parameters_error import (
    DescribeDefaultParametersErrorBody,
    describe_default_parameters_error_mapper,
)
from .describe_events_error import DescribeEventsErrorBody, describe_events_error_mapper
from .describe_export_error import DescribeExportErrorBody, describe_export_error_mapper
from .describe_global_table_error import DescribeGlobalTableErrorBody, describe_global_table_error_mapper
from .describe_global_table_settings_error import (
    DescribeGlobalTableSettingsErrorBody,
    describe_global_table_settings_error_mapper,
)
from .describe_import_error import DescribeImportErrorBody, describe_import_error_mapper
from .describe_kinesis_streaming_destination_error import (
    DescribeKinesisStreamingDestinationErrorBody,
    describe_kinesis_streaming_destination_error_mapper,
)
from .describe_limits_error import DescribeLimitsErrorBody, describe_limits_error_mapper
from .describe_parameter_groups_error import DescribeParameterGroupsErrorBody, describe_parameter_groups_error_mapper
from .describe_parameters_error import DescribeParametersErrorBody, describe_parameters_error_mapper
from .describe_stream_error import DescribeStreamErrorBody, describe_stream_error_mapper
from .describe_subnet_groups_error import DescribeSubnetGroupsErrorBody, describe_subnet_groups_error_mapper
from .describe_table_error import DescribeTableErrorBody, describe_table_error_mapper
from .describe_table_replica_auto_scaling_error import (
    DescribeTableReplicaAutoScalingErrorBody,
    describe_table_replica_auto_scaling_error_mapper,
)
from .describe_time_to_live_error import DescribeTimeToLiveErrorBody, describe_time_to_live_error_mapper
from .disable_kinesis_streaming_destination_error import (
    DisableKinesisStreamingDestinationErrorBody,
    disable_kinesis_streaming_destination_error_mapper,
)
from .enable_kinesis_streaming_destination_error import (
    EnableKinesisStreamingDestinationErrorBody,
    enable_kinesis_streaming_destination_error_mapper,
)
from .execute_statement_error import ExecuteStatementErrorBody, execute_statement_error_mapper
from .execute_transaction2_error import ExecuteTransaction2ErrorBody, execute_transaction2_error_mapper
from .execute_transaction_error import ExecuteTransactionErrorBody, execute_transaction_error_mapper
from .export_table_to_point_in_time2_error import (
    ExportTableToPointInTime2ErrorBody,
    export_table_to_point_in_time2_error_mapper,
)
from .export_table_to_point_in_time_error import (
    ExportTableToPointInTimeErrorBody,
    export_table_to_point_in_time_error_mapper,
)
from .get_item_error import GetItemErrorBody, get_item_error_mapper
from .get_records_error import GetRecordsErrorBody, get_records_error_mapper
from .get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from .get_shard_iterator_error import GetShardIteratorErrorBody, get_shard_iterator_error_mapper
from .import_table2_error import ImportTable2ErrorBody, import_table2_error_mapper
from .import_table_error import ImportTableErrorBody, import_table_error_mapper
from .increase_replication_factor2_error import (
    IncreaseReplicationFactor2ErrorBody,
    increase_replication_factor2_error_mapper,
)
from .increase_replication_factor_error import (
    IncreaseReplicationFactorErrorBody,
    increase_replication_factor_error_mapper,
)
from .list_backups_error import ListBackupsErrorBody, list_backups_error_mapper
from .list_bulk_operations_error import ListBulkOperationsErrorBody, list_bulk_operations_error_mapper
from .list_contributor_insights_error import ListContributorInsightsErrorBody, list_contributor_insights_error_mapper
from .list_exports_error import ListExportsErrorBody, list_exports_error_mapper
from .list_global_tables_error import ListGlobalTablesErrorBody, list_global_tables_error_mapper
from .list_imports_error import ListImportsErrorBody, list_imports_error_mapper
from .list_streams_error import ListStreamsErrorBody, list_streams_error_mapper
from .list_tables_error import ListTablesErrorBody, list_tables_error_mapper
from .list_tags_error import ListTagsErrorBody, list_tags_error_mapper
from .list_tags_of_resource_error import ListTagsOfResourceErrorBody, list_tags_of_resource_error_mapper
from .put_item_error import PutItemErrorBody, put_item_error_mapper
from .put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from .query2_error import Query2ErrorBody, query2_error_mapper
from .query_error import QueryErrorBody, query_error_mapper
from .reboot_node2_error import RebootNode2ErrorBody, reboot_node2_error_mapper
from .reboot_node_error import RebootNodeErrorBody, reboot_node_error_mapper
from .restore_table_from_backup2_error import RestoreTableFromBackup2ErrorBody, restore_table_from_backup2_error_mapper
from .restore_table_from_backup_error import RestoreTableFromBackupErrorBody, restore_table_from_backup_error_mapper
from .restore_table_to_point_in_time2_error import (
    RestoreTableToPointInTime2ErrorBody,
    restore_table_to_point_in_time2_error_mapper,
)
from .restore_table_to_point_in_time_error import (
    RestoreTableToPointInTimeErrorBody,
    restore_table_to_point_in_time_error_mapper,
)
from .scan2_error import Scan2ErrorBody, scan2_error_mapper
from .scan_error import ScanErrorBody, scan_error_mapper
from .search_vectors_error import SearchVectorsErrorBody, search_vectors_error_mapper
from .start_bulk_put_items_error import StartBulkPutItemsErrorBody, start_bulk_put_items_error_mapper
from .tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from .transact_get_items2_error import TransactGetItems2ErrorBody, transact_get_items2_error_mapper
from .transact_get_items_error import TransactGetItemsErrorBody, transact_get_items_error_mapper
from .transact_write_items2_error import TransactWriteItems2ErrorBody, transact_write_items2_error_mapper
from .transact_write_items_error import TransactWriteItemsErrorBody, transact_write_items_error_mapper
from .untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from .update_cluster_error import UpdateClusterErrorBody, update_cluster_error_mapper
from .update_continuous_backups_error import UpdateContinuousBackupsErrorBody, update_continuous_backups_error_mapper
from .update_contributor_insights_error import (
    UpdateContributorInsightsErrorBody,
    update_contributor_insights_error_mapper,
)
from .update_global_table_error import UpdateGlobalTableErrorBody, update_global_table_error_mapper
from .update_global_table_settings_error import (
    UpdateGlobalTableSettingsErrorBody,
    update_global_table_settings_error_mapper,
)
from .update_item_error import UpdateItemErrorBody, update_item_error_mapper
from .update_kinesis_streaming_destination_error import (
    UpdateKinesisStreamingDestinationErrorBody,
    update_kinesis_streaming_destination_error_mapper,
)
from .update_parameter_group_error import UpdateParameterGroupErrorBody, update_parameter_group_error_mapper
from .update_subnet_group_error import UpdateSubnetGroupErrorBody, update_subnet_group_error_mapper
from .update_table_error import UpdateTableErrorBody, update_table_error_mapper
from .update_table_replica_auto_scaling_error import (
    UpdateTableReplicaAutoScalingErrorBody,
    update_table_replica_auto_scaling_error_mapper,
)
from .update_time_to_live_error import UpdateTimeToLiveErrorBody, update_time_to_live_error_mapper

__all__ = [
    "BatchExecuteStatementErrorBody",
    "BatchGetItem2ErrorBody",
    "BatchGetItemErrorBody",
    "BatchWriteItemErrorBody",
    "CancelBulkOperationErrorBody",
    "CreateBackupErrorBody",
    "CreateClusterErrorBody",
    "CreateGlobalTableErrorBody",
    "CreateParameterGroupErrorBody",
    "CreateSubnetGroupErrorBody",
    "CreateTableErrorBody",
    "DecreaseReplicationFactor2ErrorBody",
    "DecreaseReplicationFactorErrorBody",
    "DeleteBackupErrorBody",
    "DeleteClusterErrorBody",
    "DeleteItemErrorBody",
    "DeleteParameterGroupErrorBody",
    "DeleteResourcePolicyErrorBody",
    "DeleteSubnetGroupErrorBody",
    "DeleteTableErrorBody",
    "DescribeBackupErrorBody",
    "DescribeBulkOperationErrorBody",
    "DescribeClustersErrorBody",
    "DescribeContinuousBackupsErrorBody",
    "DescribeContributorInsightsErrorBody",
    "DescribeDefaultParametersErrorBody",
    "DescribeEventsErrorBody",
    "DescribeExportErrorBody",
    "DescribeGlobalTableErrorBody",
    "DescribeGlobalTableSettingsErrorBody",
    "DescribeImportErrorBody",
    "DescribeKinesisStreamingDestinationErrorBody",
    "DescribeLimitsErrorBody",
    "DescribeParameterGroupsErrorBody",
    "DescribeParametersErrorBody",
    "DescribeStreamErrorBody",
    "DescribeSubnetGroupsErrorBody",
    "DescribeTableErrorBody",
    "DescribeTableReplicaAutoScalingErrorBody",
    "DescribeTimeToLiveErrorBody",
    "DisableKinesisStreamingDestinationErrorBody",
    "EnableKinesisStreamingDestinationErrorBody",
    "ExecuteStatementErrorBody",
    "ExecuteTransaction2ErrorBody",
    "ExecuteTransactionErrorBody",
    "ExportTableToPointInTime2ErrorBody",
    "ExportTableToPointInTimeErrorBody",
    "GetItemErrorBody",
    "GetRecordsErrorBody",
    "GetResourcePolicyErrorBody",
    "GetShardIteratorErrorBody",
    "ImportTable2ErrorBody",
    "ImportTableErrorBody",
    "IncreaseReplicationFactor2ErrorBody",
    "IncreaseReplicationFactorErrorBody",
    "ListBackupsErrorBody",
    "ListBulkOperationsErrorBody",
    "ListContributorInsightsErrorBody",
    "ListExportsErrorBody",
    "ListGlobalTablesErrorBody",
    "ListImportsErrorBody",
    "ListStreamsErrorBody",
    "ListTablesErrorBody",
    "ListTagsErrorBody",
    "ListTagsOfResourceErrorBody",
    "PutItemErrorBody",
    "PutResourcePolicyErrorBody",
    "Query2ErrorBody",
    "QueryErrorBody",
    "RebootNode2ErrorBody",
    "RebootNodeErrorBody",
    "RestoreTableFromBackup2ErrorBody",
    "RestoreTableFromBackupErrorBody",
    "RestoreTableToPointInTime2ErrorBody",
    "RestoreTableToPointInTimeErrorBody",
    "Scan2ErrorBody",
    "ScanErrorBody",
    "SearchVectorsErrorBody",
    "StartBulkPutItemsErrorBody",
    "TagResourceErrorBody",
    "TransactGetItems2ErrorBody",
    "TransactGetItemsErrorBody",
    "TransactWriteItems2ErrorBody",
    "TransactWriteItemsErrorBody",
    "UntagResourceErrorBody",
    "UpdateClusterErrorBody",
    "UpdateContinuousBackupsErrorBody",
    "UpdateContributorInsightsErrorBody",
    "UpdateGlobalTableErrorBody",
    "UpdateGlobalTableSettingsErrorBody",
    "UpdateItemErrorBody",
    "UpdateKinesisStreamingDestinationErrorBody",
    "UpdateParameterGroupErrorBody",
    "UpdateSubnetGroupErrorBody",
    "UpdateTableErrorBody",
    "UpdateTableReplicaAutoScalingErrorBody",
    "UpdateTimeToLiveErrorBody",
    "batch_execute_statement_error_mapper",
    "batch_get_item2_error_mapper",
    "batch_get_item_error_mapper",
    "batch_write_item_error_mapper",
    "cancel_bulk_operation_error_mapper",
    "create_backup_error_mapper",
    "create_cluster_error_mapper",
    "create_global_table_error_mapper",
    "create_parameter_group_error_mapper",
    "create_subnet_group_error_mapper",
    "create_table_error_mapper",
    "decrease_replication_factor2_error_mapper",
    "decrease_replication_factor_error_mapper",
    "delete_backup_error_mapper",
    "delete_cluster_error_mapper",
    "delete_item_error_mapper",
    "delete_parameter_group_error_mapper",
    "delete_resource_policy_error_mapper",
    "delete_subnet_group_error_mapper",
    "delete_table_error_mapper",
    "describe_backup_error_mapper",
    "describe_bulk_operation_error_mapper",
    "describe_clusters_error_mapper",
    "describe_continuous_backups_error_mapper",
    "describe_contributor_insights_error_mapper",
    "describe_default_parameters_error_mapper",
    "describe_events_error_mapper",
    "describe_export_error_mapper",
    "describe_global_table_error_mapper",
    "describe_global_table_settings_error_mapper",
    "describe_import_error_mapper",
    "describe_kinesis_streaming_destination_error_mapper",
    "describe_limits_error_mapper",
    "describe_parameter_groups_error_mapper",
    "describe_parameters_error_mapper",
    "describe_stream_error_mapper",
    "describe_subnet_groups_error_mapper",
    "describe_table_error_mapper",
    "describe_table_replica_auto_scaling_error_mapper",
    "describe_time_to_live_error_mapper",
    "disable_kinesis_streaming_destination_error_mapper",
    "enable_kinesis_streaming_destination_error_mapper",
    "execute_statement_error_mapper",
    "execute_transaction2_error_mapper",
    "execute_transaction_error_mapper",
    "export_table_to_point_in_time2_error_mapper",
    "export_table_to_point_in_time_error_mapper",
    "get_item_error_mapper",
    "get_records_error_mapper",
    "get_resource_policy_error_mapper",
    "get_shard_iterator_error_mapper",
    "import_table2_error_mapper",
    "import_table_error_mapper",
    "increase_replication_factor2_error_mapper",
    "increase_replication_factor_error_mapper",
    "list_backups_error_mapper",
    "list_bulk_operations_error_mapper",
    "list_contributor_insights_error_mapper",
    "list_exports_error_mapper",
    "list_global_tables_error_mapper",
    "list_imports_error_mapper",
    "list_streams_error_mapper",
    "list_tables_error_mapper",
    "list_tags_error_mapper",
    "list_tags_of_resource_error_mapper",
    "put_item_error_mapper",
    "put_resource_policy_error_mapper",
    "query2_error_mapper",
    "query_error_mapper",
    "reboot_node2_error_mapper",
    "reboot_node_error_mapper",
    "restore_table_from_backup2_error_mapper",
    "restore_table_from_backup_error_mapper",
    "restore_table_to_point_in_time2_error_mapper",
    "restore_table_to_point_in_time_error_mapper",
    "scan2_error_mapper",
    "scan_error_mapper",
    "search_vectors_error_mapper",
    "start_bulk_put_items_error_mapper",
    "tag_resource_error_mapper",
    "transact_get_items2_error_mapper",
    "transact_get_items_error_mapper",
    "transact_write_items2_error_mapper",
    "transact_write_items_error_mapper",
    "untag_resource_error_mapper",
    "update_cluster_error_mapper",
    "update_continuous_backups_error_mapper",
    "update_contributor_insights_error_mapper",
    "update_global_table_error_mapper",
    "update_global_table_settings_error_mapper",
    "update_item_error_mapper",
    "update_kinesis_streaming_destination_error_mapper",
    "update_parameter_group_error_mapper",
    "update_subnet_group_error_mapper",
    "update_table_error_mapper",
    "update_table_replica_auto_scaling_error_mapper",
    "update_time_to_live_error_mapper",
]

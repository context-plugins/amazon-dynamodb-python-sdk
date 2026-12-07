from . import enums
from .archival_summary import ArchivalSummary, ArchivalSummaryDict
from .attribute_definition import AttributeDefinition, AttributeDefinitionDict
from .attribute_value import AttributeValue, AttributeValueDict
from .attribute_value_update import AttributeValueUpdate, AttributeValueUpdateDict
from .auto_scaling_policy_description import AutoScalingPolicyDescription, AutoScalingPolicyDescriptionDict
from .auto_scaling_policy_update import AutoScalingPolicyUpdate, AutoScalingPolicyUpdateDict
from .auto_scaling_settings_description import AutoScalingSettingsDescription, AutoScalingSettingsDescriptionDict
from .auto_scaling_settings_update import AutoScalingSettingsUpdate, AutoScalingSettingsUpdateDict
from .auto_scaling_target_tracking_scaling_policy_configuration_description import (
    AutoScalingTargetTrackingScalingPolicyConfigurationDescription,
    AutoScalingTargetTrackingScalingPolicyConfigurationDescriptionDict,
)
from .auto_scaling_target_tracking_scaling_policy_configuration_update import (
    AutoScalingTargetTrackingScalingPolicyConfigurationUpdate,
    AutoScalingTargetTrackingScalingPolicyConfigurationUpdateDict,
)
from .backup_description import BackupDescription, BackupDescriptionDict
from .backup_details import BackupDetails, BackupDetailsDict
from .backup_in_use_exception import BackupInUseException, BackupInUseExceptionDict
from .backup_in_use_exception_error import BackupInUseExceptionError, BackupInUseExceptionErrorDict
from .backup_not_found_exception import BackupNotFoundException, BackupNotFoundExceptionDict
from .backup_not_found_exception_error import BackupNotFoundExceptionError, BackupNotFoundExceptionErrorDict
from .backup_summary import BackupSummary, BackupSummaryDict
from .batch_execute_statement_input import BatchExecuteStatementInput, BatchExecuteStatementInputDict
from .batch_execute_statement_output import BatchExecuteStatementOutput, BatchExecuteStatementOutputDict
from .batch_get_item_input import BatchGetItemInput, BatchGetItemInputDict
from .batch_get_item_output import BatchGetItemOutput, BatchGetItemOutputDict
from .batch_statement_error import BatchStatementError, BatchStatementErrorDict
from .batch_statement_request import BatchStatementRequest, BatchStatementRequestDict
from .batch_statement_response import BatchStatementResponse, BatchStatementResponseDict
from .batch_write_item_input import BatchWriteItemInput, BatchWriteItemInputDict
from .batch_write_item_output import BatchWriteItemOutput, BatchWriteItemOutputDict
from .billing_mode_summary import BillingModeSummary, BillingModeSummaryDict
from .bulk_operation_bytes import BulkOperationBytes, BulkOperationBytesDict
from .bulk_operation_description import BulkOperationDescription, BulkOperationDescriptionDict
from .bulk_operation_summary import BulkOperationSummary, BulkOperationSummaryDict
from .bulk_operation_table_detail import BulkOperationTableDetail, BulkOperationTableDetailDict
from .bulk_operation_usage import BulkOperationUsage, BulkOperationUsageDict
from .bulk_operation_vector_bytes import BulkOperationVectorBytes, BulkOperationVectorBytesDict
from .cancel_bulk_operation_input import CancelBulkOperationInput, CancelBulkOperationInputDict
from .cancel_bulk_operation_output import CancelBulkOperationOutput, CancelBulkOperationOutputDict
from .capacity import Capacity, CapacityDict
from .cluster import Cluster, ClusterDict
from .cluster_already_exists_fault import ClusterAlreadyExistsFault, ClusterAlreadyExistsFaultDict
from .cluster_already_exists_fault_error import ClusterAlreadyExistsFaultError, ClusterAlreadyExistsFaultErrorDict
from .cluster_not_found_fault import ClusterNotFoundFault, ClusterNotFoundFaultDict
from .cluster_not_found_fault_error import ClusterNotFoundFaultError, ClusterNotFoundFaultErrorDict
from .condition import Condition, ConditionDict
from .condition_check import ConditionCheck, ConditionCheckDict
from .conditional_check_failed_exception import ConditionalCheckFailedException, ConditionalCheckFailedExceptionDict
from .conditional_check_failed_exception_error import (
    ConditionalCheckFailedExceptionError,
    ConditionalCheckFailedExceptionErrorDict,
)
from .consumed_capacity import ConsumedCapacity, ConsumedCapacityDict
from .continuous_backups_description import ContinuousBackupsDescription, ContinuousBackupsDescriptionDict
from .continuous_backups_unavailable_exception import (
    ContinuousBackupsUnavailableException,
    ContinuousBackupsUnavailableExceptionDict,
)
from .continuous_backups_unavailable_exception_error import (
    ContinuousBackupsUnavailableExceptionError,
    ContinuousBackupsUnavailableExceptionErrorDict,
)
from .contributor_insights_summary import ContributorInsightsSummary, ContributorInsightsSummaryDict
from .create_backup_input import CreateBackupInput, CreateBackupInputDict
from .create_backup_output import CreateBackupOutput, CreateBackupOutputDict
from .create_cluster_request import CreateClusterRequest, CreateClusterRequestDict
from .create_cluster_response import CreateClusterResponse, CreateClusterResponseDict
from .create_global_secondary_index_action import CreateGlobalSecondaryIndexAction, CreateGlobalSecondaryIndexActionDict
from .create_global_table_input import CreateGlobalTableInput, CreateGlobalTableInputDict
from .create_global_table_output import CreateGlobalTableOutput, CreateGlobalTableOutputDict
from .create_global_table_witness_group_member_action import (
    CreateGlobalTableWitnessGroupMemberAction,
    CreateGlobalTableWitnessGroupMemberActionDict,
)
from .create_parameter_group_request import CreateParameterGroupRequest, CreateParameterGroupRequestDict
from .create_parameter_group_response import CreateParameterGroupResponse, CreateParameterGroupResponseDict
from .create_replica_action import CreateReplicaAction, CreateReplicaActionDict
from .create_replication_group_member_action import (
    CreateReplicationGroupMemberAction,
    CreateReplicationGroupMemberActionDict,
)
from .create_subnet_group_request import CreateSubnetGroupRequest, CreateSubnetGroupRequestDict
from .create_subnet_group_response import CreateSubnetGroupResponse, CreateSubnetGroupResponseDict
from .create_table_input import CreateTableInput, CreateTableInputDict
from .create_table_output import CreateTableOutput, CreateTableOutputDict
from .create_vector_index_action import CreateVectorIndexAction, CreateVectorIndexActionDict
from .csv_options import CsvOptions, CsvOptionsDict
from .dax_endpoint import DaxEndpoint, DaxEndpointDict
from .dax_sse_description import DaxSseDescription, DaxSseDescriptionDict
from .dax_sse_specification import DaxSseSpecification, DaxSseSpecificationDict
from .dax_tag import DaxTag, DaxTagDict
from .decrease_replication_factor_request import DecreaseReplicationFactorRequest, DecreaseReplicationFactorRequestDict
from .decrease_replication_factor_response import (
    DecreaseReplicationFactorResponse,
    DecreaseReplicationFactorResponseDict,
)
from .delete import Delete, DeleteDict
from .delete_backup_input import DeleteBackupInput, DeleteBackupInputDict
from .delete_backup_output import DeleteBackupOutput, DeleteBackupOutputDict
from .delete_cluster_request import DeleteClusterRequest, DeleteClusterRequestDict
from .delete_cluster_response import DeleteClusterResponse, DeleteClusterResponseDict
from .delete_global_secondary_index_action import DeleteGlobalSecondaryIndexAction, DeleteGlobalSecondaryIndexActionDict
from .delete_global_table_witness_group_member_action import (
    DeleteGlobalTableWitnessGroupMemberAction,
    DeleteGlobalTableWitnessGroupMemberActionDict,
)
from .delete_item_input import DeleteItemInput, DeleteItemInputDict
from .delete_item_output import DeleteItemOutput, DeleteItemOutputDict
from .delete_parameter_group_request import DeleteParameterGroupRequest, DeleteParameterGroupRequestDict
from .delete_parameter_group_response import DeleteParameterGroupResponse, DeleteParameterGroupResponseDict
from .delete_replica_action import DeleteReplicaAction, DeleteReplicaActionDict
from .delete_replication_group_member_action import (
    DeleteReplicationGroupMemberAction,
    DeleteReplicationGroupMemberActionDict,
)
from .delete_request import DeleteRequest, DeleteRequestDict
from .delete_resource_policy_input import DeleteResourcePolicyInput, DeleteResourcePolicyInputDict
from .delete_resource_policy_output import DeleteResourcePolicyOutput, DeleteResourcePolicyOutputDict
from .delete_subnet_group_request import DeleteSubnetGroupRequest, DeleteSubnetGroupRequestDict
from .delete_subnet_group_response import DeleteSubnetGroupResponse, DeleteSubnetGroupResponseDict
from .delete_table_input import DeleteTableInput, DeleteTableInputDict
from .delete_table_output import DeleteTableOutput, DeleteTableOutputDict
from .delete_vector_index_action import DeleteVectorIndexAction, DeleteVectorIndexActionDict
from .describe_backup_input import DescribeBackupInput, DescribeBackupInputDict
from .describe_backup_output import DescribeBackupOutput, DescribeBackupOutputDict
from .describe_bulk_operation_input import DescribeBulkOperationInput, DescribeBulkOperationInputDict
from .describe_bulk_operation_output import DescribeBulkOperationOutput, DescribeBulkOperationOutputDict
from .describe_clusters_request import DescribeClustersRequest, DescribeClustersRequestDict
from .describe_clusters_response import DescribeClustersResponse, DescribeClustersResponseDict
from .describe_continuous_backups_input import DescribeContinuousBackupsInput, DescribeContinuousBackupsInputDict
from .describe_continuous_backups_output import DescribeContinuousBackupsOutput, DescribeContinuousBackupsOutputDict
from .describe_contributor_insights_input import DescribeContributorInsightsInput, DescribeContributorInsightsInputDict
from .describe_contributor_insights_output import (
    DescribeContributorInsightsOutput,
    DescribeContributorInsightsOutputDict,
)
from .describe_default_parameters_request import DescribeDefaultParametersRequest, DescribeDefaultParametersRequestDict
from .describe_default_parameters_response import (
    DescribeDefaultParametersResponse,
    DescribeDefaultParametersResponseDict,
)
from .describe_endpoints_response import DescribeEndpointsResponse, DescribeEndpointsResponseDict
from .describe_events_request import DescribeEventsRequest, DescribeEventsRequestDict
from .describe_events_response import DescribeEventsResponse, DescribeEventsResponseDict
from .describe_export_input import DescribeExportInput, DescribeExportInputDict
from .describe_export_output import DescribeExportOutput, DescribeExportOutputDict
from .describe_global_table_input import DescribeGlobalTableInput, DescribeGlobalTableInputDict
from .describe_global_table_output import DescribeGlobalTableOutput, DescribeGlobalTableOutputDict
from .describe_global_table_settings_input import DescribeGlobalTableSettingsInput, DescribeGlobalTableSettingsInputDict
from .describe_global_table_settings_output import (
    DescribeGlobalTableSettingsOutput,
    DescribeGlobalTableSettingsOutputDict,
)
from .describe_import_input import DescribeImportInput, DescribeImportInputDict
from .describe_import_output import DescribeImportOutput, DescribeImportOutputDict
from .describe_kinesis_streaming_destination_input import (
    DescribeKinesisStreamingDestinationInput,
    DescribeKinesisStreamingDestinationInputDict,
)
from .describe_kinesis_streaming_destination_output import (
    DescribeKinesisStreamingDestinationOutput,
    DescribeKinesisStreamingDestinationOutputDict,
)
from .describe_limits_output import DescribeLimitsOutput, DescribeLimitsOutputDict
from .describe_parameter_groups_request import DescribeParameterGroupsRequest, DescribeParameterGroupsRequestDict
from .describe_parameter_groups_response import DescribeParameterGroupsResponse, DescribeParameterGroupsResponseDict
from .describe_parameters_request import DescribeParametersRequest, DescribeParametersRequestDict
from .describe_parameters_response import DescribeParametersResponse, DescribeParametersResponseDict
from .describe_stream_input import DescribeStreamInput, DescribeStreamInputDict
from .describe_stream_output import DescribeStreamOutput, DescribeStreamOutputDict
from .describe_subnet_groups_request import DescribeSubnetGroupsRequest, DescribeSubnetGroupsRequestDict
from .describe_subnet_groups_response import DescribeSubnetGroupsResponse, DescribeSubnetGroupsResponseDict
from .describe_table_input import DescribeTableInput, DescribeTableInputDict
from .describe_table_output import DescribeTableOutput, DescribeTableOutputDict
from .describe_table_replica_auto_scaling_input import (
    DescribeTableReplicaAutoScalingInput,
    DescribeTableReplicaAutoScalingInputDict,
)
from .describe_table_replica_auto_scaling_output import (
    DescribeTableReplicaAutoScalingOutput,
    DescribeTableReplicaAutoScalingOutputDict,
)
from .describe_time_to_live_input import DescribeTimeToLiveInput, DescribeTimeToLiveInputDict
from .describe_time_to_live_output import DescribeTimeToLiveOutput, DescribeTimeToLiveOutputDict
from .disassociate_replication_group_member_action import (
    DisassociateReplicationGroupMemberAction,
    DisassociateReplicationGroupMemberActionDict,
)
from .enable_kinesis_streaming_configuration import (
    EnableKinesisStreamingConfiguration,
    EnableKinesisStreamingConfigurationDict,
)
from .endpoint import Endpoint, EndpointDict
from .event import Event, EventDict
from .execute_statement_input import ExecuteStatementInput, ExecuteStatementInputDict
from .execute_statement_output import ExecuteStatementOutput, ExecuteStatementOutputDict
from .execute_transaction_input import ExecuteTransactionInput, ExecuteTransactionInputDict
from .execute_transaction_output import ExecuteTransactionOutput, ExecuteTransactionOutputDict
from .expected_attribute_value import ExpectedAttributeValue, ExpectedAttributeValueDict
from .expired_iterator_exception import ExpiredIteratorException, ExpiredIteratorExceptionDict
from .expired_iterator_exception_error import ExpiredIteratorExceptionError, ExpiredIteratorExceptionErrorDict
from .export_conflict_exception import ExportConflictException, ExportConflictExceptionDict
from .export_conflict_exception_error import ExportConflictExceptionError, ExportConflictExceptionErrorDict
from .export_description import ExportDescription, ExportDescriptionDict
from .export_not_found_exception import ExportNotFoundException, ExportNotFoundExceptionDict
from .export_not_found_exception_error import ExportNotFoundExceptionError, ExportNotFoundExceptionErrorDict
from .export_summary import ExportSummary, ExportSummaryDict
from .export_table_to_point_in_time_input import ExportTableToPointInTimeInput, ExportTableToPointInTimeInputDict
from .export_table_to_point_in_time_output import ExportTableToPointInTimeOutput, ExportTableToPointInTimeOutputDict
from .failure_exception import FailureException, FailureExceptionDict
from .filter_specification import FilterSpecification, FilterSpecificationDict
from .get import Get, GetDict
from .get_item_input import GetItemInput, GetItemInputDict
from .get_item_output import GetItemOutput, GetItemOutputDict
from .get_records_input import GetRecordsInput, GetRecordsInputDict
from .get_records_output import GetRecordsOutput, GetRecordsOutputDict
from .get_resource_policy_input import GetResourcePolicyInput, GetResourcePolicyInputDict
from .get_resource_policy_output import GetResourcePolicyOutput, GetResourcePolicyOutputDict
from .get_shard_iterator_input import GetShardIteratorInput, GetShardIteratorInputDict
from .get_shard_iterator_output import GetShardIteratorOutput, GetShardIteratorOutputDict
from .global_secondary_index import GlobalSecondaryIndex, GlobalSecondaryIndexDict
from .global_secondary_index_auto_scaling_update import (
    GlobalSecondaryIndexAutoScalingUpdate,
    GlobalSecondaryIndexAutoScalingUpdateDict,
)
from .global_secondary_index_description import GlobalSecondaryIndexDescription, GlobalSecondaryIndexDescriptionDict
from .global_secondary_index_info import GlobalSecondaryIndexInfo, GlobalSecondaryIndexInfoDict
from .global_secondary_index_update import GlobalSecondaryIndexUpdate, GlobalSecondaryIndexUpdateDict
from .global_secondary_index_warm_throughput_description import (
    GlobalSecondaryIndexWarmThroughputDescription,
    GlobalSecondaryIndexWarmThroughputDescriptionDict,
)
from .global_table import GlobalTable, GlobalTableDict
from .global_table_already_exists_exception import (
    GlobalTableAlreadyExistsException,
    GlobalTableAlreadyExistsExceptionDict,
)
from .global_table_already_exists_exception_error import (
    GlobalTableAlreadyExistsExceptionError,
    GlobalTableAlreadyExistsExceptionErrorDict,
)
from .global_table_description import GlobalTableDescription, GlobalTableDescriptionDict
from .global_table_global_secondary_index_settings_update import (
    GlobalTableGlobalSecondaryIndexSettingsUpdate,
    GlobalTableGlobalSecondaryIndexSettingsUpdateDict,
)
from .global_table_not_found_exception import GlobalTableNotFoundException, GlobalTableNotFoundExceptionDict
from .global_table_not_found_exception_error import (
    GlobalTableNotFoundExceptionError,
    GlobalTableNotFoundExceptionErrorDict,
)
from .global_table_witness_description import GlobalTableWitnessDescription, GlobalTableWitnessDescriptionDict
from .global_table_witness_group_update import GlobalTableWitnessGroupUpdate, GlobalTableWitnessGroupUpdateDict
from .idempotent_parameter_mismatch_exception import (
    IdempotentParameterMismatchException,
    IdempotentParameterMismatchExceptionDict,
)
from .idempotent_parameter_mismatch_exception_error import (
    IdempotentParameterMismatchExceptionError,
    IdempotentParameterMismatchExceptionErrorDict,
)
from .identity import Identity, IdentityDict
from .import_conflict_exception import ImportConflictException, ImportConflictExceptionDict
from .import_conflict_exception_error import ImportConflictExceptionError, ImportConflictExceptionErrorDict
from .import_not_found_exception import ImportNotFoundException, ImportNotFoundExceptionDict
from .import_not_found_exception_error import ImportNotFoundExceptionError, ImportNotFoundExceptionErrorDict
from .import_summary import ImportSummary, ImportSummaryDict
from .import_table_description import ImportTableDescription, ImportTableDescriptionDict
from .import_table_description_amazon_dynamo_db_tables_api import (
    ImportTableDescriptionAmazonDynamoDbTablesApi,
    ImportTableDescriptionAmazonDynamoDbTablesApiDict,
)
from .import_table_input import ImportTableInput, ImportTableInputDict
from .import_table_output import ImportTableOutput, ImportTableOutputDict
from .increase_replication_factor_request import IncreaseReplicationFactorRequest, IncreaseReplicationFactorRequestDict
from .increase_replication_factor_response import (
    IncreaseReplicationFactorResponse,
    IncreaseReplicationFactorResponseDict,
)
from .incremental_export_specification import IncrementalExportSpecification, IncrementalExportSpecificationDict
from .input_format_options import InputFormatOptions, InputFormatOptionsDict
from .input_s3_configuration import InputS3Configuration, InputS3ConfigurationDict
from .insufficient_cluster_capacity_fault import InsufficientClusterCapacityFault, InsufficientClusterCapacityFaultDict
from .insufficient_cluster_capacity_fault_error import (
    InsufficientClusterCapacityFaultError,
    InsufficientClusterCapacityFaultErrorDict,
)
from .internal_server_error import InternalServerError, InternalServerErrorDict
from .internal_server_error_error import InternalServerErrorError, InternalServerErrorErrorDict
from .invalid_arn_fault import InvalidArnFault, InvalidArnFaultDict
from .invalid_arn_fault_error import InvalidArnFaultError, InvalidArnFaultErrorDict
from .invalid_cluster_state_fault import InvalidClusterStateFault, InvalidClusterStateFaultDict
from .invalid_cluster_state_fault_error import InvalidClusterStateFaultError, InvalidClusterStateFaultErrorDict
from .invalid_endpoint_exception import InvalidEndpointException, InvalidEndpointExceptionDict
from .invalid_endpoint_exception_error import InvalidEndpointExceptionError, InvalidEndpointExceptionErrorDict
from .invalid_parameter_combination_exception import (
    InvalidParameterCombinationException,
    InvalidParameterCombinationExceptionDict,
)
from .invalid_parameter_combination_exception_error import (
    InvalidParameterCombinationExceptionError,
    InvalidParameterCombinationExceptionErrorDict,
)
from .invalid_restore_time_exception import InvalidRestoreTimeException, InvalidRestoreTimeExceptionDict
from .invalid_restore_time_exception_error import InvalidRestoreTimeExceptionError, InvalidRestoreTimeExceptionErrorDict
from .invalid_subnet import InvalidSubnet, InvalidSubnetDict
from .invalid_subnet_error import InvalidSubnetError, InvalidSubnetErrorDict
from .item_collection_metrics import ItemCollectionMetrics, ItemCollectionMetricsDict
from .item_collection_size_limit_exceeded_exception import (
    ItemCollectionSizeLimitExceededException,
    ItemCollectionSizeLimitExceededExceptionDict,
)
from .item_collection_size_limit_exceeded_exception_error import (
    ItemCollectionSizeLimitExceededExceptionError,
    ItemCollectionSizeLimitExceededExceptionErrorDict,
)
from .item_response import ItemResponse, ItemResponseDict
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .keys_and_attributes import KeysAndAttributes, KeysAndAttributesDict
from .kinesis_data_stream_destination import KinesisDataStreamDestination, KinesisDataStreamDestinationDict
from .kinesis_streaming_destination_input import KinesisStreamingDestinationInput, KinesisStreamingDestinationInputDict
from .kinesis_streaming_destination_output import (
    KinesisStreamingDestinationOutput,
    KinesisStreamingDestinationOutputDict,
)
from .limit_exceeded_exception import LimitExceededException, LimitExceededExceptionDict
from .limit_exceeded_exception_error import LimitExceededExceptionError, LimitExceededExceptionErrorDict
from .list_backups_input import ListBackupsInput, ListBackupsInputDict
from .list_backups_output import ListBackupsOutput, ListBackupsOutputDict
from .list_bulk_operations_input import ListBulkOperationsInput, ListBulkOperationsInputDict
from .list_bulk_operations_output import ListBulkOperationsOutput, ListBulkOperationsOutputDict
from .list_contributor_insights_input import ListContributorInsightsInput, ListContributorInsightsInputDict
from .list_contributor_insights_output import ListContributorInsightsOutput, ListContributorInsightsOutputDict
from .list_exports_input import ListExportsInput, ListExportsInputDict
from .list_exports_output import ListExportsOutput, ListExportsOutputDict
from .list_global_tables_input import ListGlobalTablesInput, ListGlobalTablesInputDict
from .list_global_tables_output import ListGlobalTablesOutput, ListGlobalTablesOutputDict
from .list_imports_input import ListImportsInput, ListImportsInputDict
from .list_imports_output import ListImportsOutput, ListImportsOutputDict
from .list_streams_input import ListStreamsInput, ListStreamsInputDict
from .list_streams_output import ListStreamsOutput, ListStreamsOutputDict
from .list_tables_input import ListTablesInput, ListTablesInputDict
from .list_tables_output import ListTablesOutput, ListTablesOutputDict
from .list_tags_of_resource_input import ListTagsOfResourceInput, ListTagsOfResourceInputDict
from .list_tags_of_resource_output import ListTagsOfResourceOutput, ListTagsOfResourceOutputDict
from .list_tags_request import ListTagsRequest, ListTagsRequestDict
from .list_tags_response import ListTagsResponse, ListTagsResponseDict
from .local_secondary_index import LocalSecondaryIndex, LocalSecondaryIndexDict
from .local_secondary_index_description import LocalSecondaryIndexDescription, LocalSecondaryIndexDescriptionDict
from .local_secondary_index_info import LocalSecondaryIndexInfo, LocalSecondaryIndexInfoDict
from .node import Node, NodeDict
from .node_type_specific_value import NodeTypeSpecificValue, NodeTypeSpecificValueDict
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .on_demand_throughput_override import OnDemandThroughputOverride, OnDemandThroughputOverrideDict
from .output_s3_configuration import OutputS3Configuration, OutputS3ConfigurationDict
from .parameter import Parameter, ParameterDict
from .parameter_group import ParameterGroup, ParameterGroupDict
from .parameter_group_not_found_fault import ParameterGroupNotFoundFault, ParameterGroupNotFoundFaultDict
from .parameter_group_not_found_fault_error import (
    ParameterGroupNotFoundFaultError,
    ParameterGroupNotFoundFaultErrorDict,
)
from .parameter_group_status import ParameterGroupStatus, ParameterGroupStatusDict
from .parameter_name_value import ParameterNameValue, ParameterNameValueDict
from .parameterized_statement import ParameterizedStatement, ParameterizedStatementDict
from .point_in_time_recovery_description import PointInTimeRecoveryDescription, PointInTimeRecoveryDescriptionDict
from .point_in_time_recovery_specification import PointInTimeRecoverySpecification, PointInTimeRecoverySpecificationDict
from .policy_not_found_exception import PolicyNotFoundException, PolicyNotFoundExceptionDict
from .policy_not_found_exception_error import PolicyNotFoundExceptionError, PolicyNotFoundExceptionErrorDict
from .projection import Projection, ProjectionDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict
from .provisioned_throughput_description import ProvisionedThroughputDescription, ProvisionedThroughputDescriptionDict
from .provisioned_throughput_exceeded_exception import (
    ProvisionedThroughputExceededException,
    ProvisionedThroughputExceededExceptionDict,
)
from .provisioned_throughput_exceeded_exception_error import (
    ProvisionedThroughputExceededExceptionError,
    ProvisionedThroughputExceededExceptionErrorDict,
)
from .provisioned_throughput_override import ProvisionedThroughputOverride, ProvisionedThroughputOverrideDict
from .put import Put, PutDict
from .put_item_input import PutItemInput, PutItemInputDict
from .put_item_output import PutItemOutput, PutItemOutputDict
from .put_request import PutRequest, PutRequestDict
from .put_resource_policy_input import PutResourcePolicyInput, PutResourcePolicyInputDict
from .put_resource_policy_output import PutResourcePolicyOutput, PutResourcePolicyOutputDict
from .query_input import QueryInput, QueryInputDict
from .query_output import QueryOutput, QueryOutputDict
from .reboot_node_request import RebootNodeRequest, RebootNodeRequestDict
from .reboot_node_response import RebootNodeResponse, RebootNodeResponseDict
from .record import Record, RecordDict
from .replica import Replica, ReplicaDict
from .replica_auto_scaling_description import ReplicaAutoScalingDescription, ReplicaAutoScalingDescriptionDict
from .replica_auto_scaling_update import ReplicaAutoScalingUpdate, ReplicaAutoScalingUpdateDict
from .replica_description import ReplicaDescription, ReplicaDescriptionDict
from .replica_description_amazon_dynamo_db_tables_api import (
    ReplicaDescriptionAmazonDynamoDbTablesApi,
    ReplicaDescriptionAmazonDynamoDbTablesApiDict,
)
from .replica_global_secondary_index import ReplicaGlobalSecondaryIndex, ReplicaGlobalSecondaryIndexDict
from .replica_global_secondary_index_auto_scaling_description import (
    ReplicaGlobalSecondaryIndexAutoScalingDescription,
    ReplicaGlobalSecondaryIndexAutoScalingDescriptionDict,
)
from .replica_global_secondary_index_auto_scaling_update import (
    ReplicaGlobalSecondaryIndexAutoScalingUpdate,
    ReplicaGlobalSecondaryIndexAutoScalingUpdateDict,
)
from .replica_global_secondary_index_description import (
    ReplicaGlobalSecondaryIndexDescription,
    ReplicaGlobalSecondaryIndexDescriptionDict,
)
from .replica_global_secondary_index_settings_description import (
    ReplicaGlobalSecondaryIndexSettingsDescription,
    ReplicaGlobalSecondaryIndexSettingsDescriptionDict,
)
from .replica_global_secondary_index_settings_update import (
    ReplicaGlobalSecondaryIndexSettingsUpdate,
    ReplicaGlobalSecondaryIndexSettingsUpdateDict,
)
from .replica_settings_description import ReplicaSettingsDescription, ReplicaSettingsDescriptionDict
from .replica_settings_update import ReplicaSettingsUpdate, ReplicaSettingsUpdateDict
from .replica_update import ReplicaUpdate, ReplicaUpdateDict
from .replication_group_update import ReplicationGroupUpdate, ReplicationGroupUpdateDict
from .request_limit_exceeded import RequestLimitExceeded, RequestLimitExceededDict
from .request_limit_exceeded_error import RequestLimitExceededError, RequestLimitExceededErrorDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .restore_summary import RestoreSummary, RestoreSummaryDict
from .restore_table_from_backup_input import RestoreTableFromBackupInput, RestoreTableFromBackupInputDict
from .restore_table_from_backup_output import RestoreTableFromBackupOutput, RestoreTableFromBackupOutputDict
from .restore_table_to_point_in_time_input import RestoreTableToPointInTimeInput, RestoreTableToPointInTimeInputDict
from .restore_table_to_point_in_time_output import RestoreTableToPointInTimeOutput, RestoreTableToPointInTimeOutputDict
from .s3_bucket_source import S3BucketSource, S3BucketSourceDict
from .scan_input import ScanInput, ScanInputDict
from .scan_output import ScanOutput, ScanOutputDict
from .search_result_item import SearchResultItem, SearchResultItemDict
from .search_schema_element import SearchSchemaElement, SearchSchemaElementDict
from .search_vectors_input import SearchVectorsInput, SearchVectorsInputDict
from .search_vectors_output import SearchVectorsOutput, SearchVectorsOutputDict
from .security_group_membership import SecurityGroupMembership, SecurityGroupMembershipDict
from .sequence_number_range import SequenceNumberRange, SequenceNumberRangeDict
from .service_linked_role_not_found_fault import ServiceLinkedRoleNotFoundFault, ServiceLinkedRoleNotFoundFaultDict
from .service_linked_role_not_found_fault_error import (
    ServiceLinkedRoleNotFoundFaultError,
    ServiceLinkedRoleNotFoundFaultErrorDict,
)
from .shard import Shard, ShardDict
from .shard_filter import ShardFilter, ShardFilterDict
from .source_table_details import SourceTableDetails, SourceTableDetailsDict
from .source_table_feature_details import SourceTableFeatureDetails, SourceTableFeatureDetailsDict
from .sse_description import SseDescription, SseDescriptionDict
from .sse_description_amazon_dynamo_db_tables_api import (
    SseDescriptionAmazonDynamoDbTablesApi,
    SseDescriptionAmazonDynamoDbTablesApiDict,
)
from .sse_specification import SseSpecification, SseSpecificationDict
from .start_bulk_put_items_input import StartBulkPutItemsInput, StartBulkPutItemsInputDict
from .start_bulk_put_items_output import StartBulkPutItemsOutput, StartBulkPutItemsOutputDict
from .stream import Stream, StreamDict
from .stream_description import StreamDescription, StreamDescriptionDict
from .stream_record import StreamRecord, StreamRecordDict
from .stream_specification import StreamSpecification, StreamSpecificationDict
from .subnet import Subnet, SubnetDict
from .subnet_group import SubnetGroup, SubnetGroupDict
from .subnet_group_not_found_fault import SubnetGroupNotFoundFault, SubnetGroupNotFoundFaultDict
from .subnet_group_not_found_fault_error import SubnetGroupNotFoundFaultError, SubnetGroupNotFoundFaultErrorDict
from .table_auto_scaling_description import TableAutoScalingDescription, TableAutoScalingDescriptionDict
from .table_class_summary import TableClassSummary, TableClassSummaryDict
from .table_class_summary_amazon_dynamo_db_tables_api import (
    TableClassSummaryAmazonDynamoDbTablesApi,
    TableClassSummaryAmazonDynamoDbTablesApiDict,
)
from .table_creation_parameters import TableCreationParameters, TableCreationParametersDict
from .table_creation_parameters_amazon_dynamo_db_tables_api import (
    TableCreationParametersAmazonDynamoDbTablesApi,
    TableCreationParametersAmazonDynamoDbTablesApiDict,
)
from .table_description import TableDescription, TableDescriptionDict
from .table_not_found_exception import TableNotFoundException, TableNotFoundExceptionDict
from .table_not_found_exception_error import TableNotFoundExceptionError, TableNotFoundExceptionErrorDict
from .table_warm_throughput_description import TableWarmThroughputDescription, TableWarmThroughputDescriptionDict
from .tag_model import TagModel, TagModelDict
from .tag_resource_input import TagResourceInput, TagResourceInputDict
from .throttling_reason import ThrottlingReason, ThrottlingReasonDict
from .time_to_live_description import TimeToLiveDescription, TimeToLiveDescriptionDict
from .time_to_live_specification import TimeToLiveSpecification, TimeToLiveSpecificationDict
from .transact_get_item import TransactGetItem, TransactGetItemDict
from .transact_get_items_input import TransactGetItemsInput, TransactGetItemsInputDict
from .transact_get_items_output import TransactGetItemsOutput, TransactGetItemsOutputDict
from .transact_write_item import TransactWriteItem, TransactWriteItemDict
from .transact_write_items_input import TransactWriteItemsInput, TransactWriteItemsInputDict
from .transact_write_items_input_amazon_dynamo_db_transactions_api import (
    TransactWriteItemsInputAmazonDynamoDbTransactionsApi,
    TransactWriteItemsInputAmazonDynamoDbTransactionsApiDict,
)
from .transact_write_items_output import TransactWriteItemsOutput, TransactWriteItemsOutputDict
from .untag_resource_input import UntagResourceInput, UntagResourceInputDict
from .update import Update, UpdateDict
from .update_cluster_request import UpdateClusterRequest, UpdateClusterRequestDict
from .update_cluster_response import UpdateClusterResponse, UpdateClusterResponseDict
from .update_continuous_backups_input import UpdateContinuousBackupsInput, UpdateContinuousBackupsInputDict
from .update_continuous_backups_output import UpdateContinuousBackupsOutput, UpdateContinuousBackupsOutputDict
from .update_contributor_insights_input import UpdateContributorInsightsInput, UpdateContributorInsightsInputDict
from .update_contributor_insights_output import UpdateContributorInsightsOutput, UpdateContributorInsightsOutputDict
from .update_global_secondary_index_action import UpdateGlobalSecondaryIndexAction, UpdateGlobalSecondaryIndexActionDict
from .update_global_table_input import UpdateGlobalTableInput, UpdateGlobalTableInputDict
from .update_global_table_output import UpdateGlobalTableOutput, UpdateGlobalTableOutputDict
from .update_global_table_settings_input import UpdateGlobalTableSettingsInput, UpdateGlobalTableSettingsInputDict
from .update_global_table_settings_output import UpdateGlobalTableSettingsOutput, UpdateGlobalTableSettingsOutputDict
from .update_item_input import UpdateItemInput, UpdateItemInputDict
from .update_item_output import UpdateItemOutput, UpdateItemOutputDict
from .update_kinesis_streaming_configuration import (
    UpdateKinesisStreamingConfiguration,
    UpdateKinesisStreamingConfigurationDict,
)
from .update_kinesis_streaming_destination_input import (
    UpdateKinesisStreamingDestinationInput,
    UpdateKinesisStreamingDestinationInputDict,
)
from .update_kinesis_streaming_destination_output import (
    UpdateKinesisStreamingDestinationOutput,
    UpdateKinesisStreamingDestinationOutputDict,
)
from .update_parameter_group_request import UpdateParameterGroupRequest, UpdateParameterGroupRequestDict
from .update_parameter_group_response import UpdateParameterGroupResponse, UpdateParameterGroupResponseDict
from .update_replication_group_member_action import (
    UpdateReplicationGroupMemberAction,
    UpdateReplicationGroupMemberActionDict,
)
from .update_subnet_group_request import UpdateSubnetGroupRequest, UpdateSubnetGroupRequestDict
from .update_subnet_group_response import UpdateSubnetGroupResponse, UpdateSubnetGroupResponseDict
from .update_table_input import UpdateTableInput, UpdateTableInputDict
from .update_table_output import UpdateTableOutput, UpdateTableOutputDict
from .update_table_replica_auto_scaling_input import (
    UpdateTableReplicaAutoScalingInput,
    UpdateTableReplicaAutoScalingInputDict,
)
from .update_table_replica_auto_scaling_output import (
    UpdateTableReplicaAutoScalingOutput,
    UpdateTableReplicaAutoScalingOutputDict,
)
from .update_time_to_live_input import UpdateTimeToLiveInput, UpdateTimeToLiveInputDict
from .update_time_to_live_output import UpdateTimeToLiveOutput, UpdateTimeToLiveOutputDict
from .vector_attribute_definition import VectorAttributeDefinition, VectorAttributeDefinitionDict
from .vector_capacity import VectorCapacity, VectorCapacityDict
from .vector_index import VectorIndex, VectorIndexDict
from .vector_index_description import VectorIndexDescription, VectorIndexDescriptionDict
from .vector_index_description_amazon_dynamo_db_tables_api import (
    VectorIndexDescriptionAmazonDynamoDbTablesApi,
    VectorIndexDescriptionAmazonDynamoDbTablesApiDict,
)
from .vector_index_info import VectorIndexInfo, VectorIndexInfoDict
from .vector_index_update import VectorIndexUpdate, VectorIndexUpdateDict
from .warm_throughput import WarmThroughput, WarmThroughputDict
from .write_request import WriteRequest, WriteRequestDict

__all__ = [
    "enums",
    "ArchivalSummary",
    "ArchivalSummaryDict",
    "AttributeDefinition",
    "AttributeDefinitionDict",
    "AttributeValue",
    "AttributeValueDict",
    "AttributeValueUpdate",
    "AttributeValueUpdateDict",
    "AutoScalingPolicyDescription",
    "AutoScalingPolicyDescriptionDict",
    "AutoScalingPolicyUpdate",
    "AutoScalingPolicyUpdateDict",
    "AutoScalingSettingsDescription",
    "AutoScalingSettingsDescriptionDict",
    "AutoScalingSettingsUpdate",
    "AutoScalingSettingsUpdateDict",
    "AutoScalingTargetTrackingScalingPolicyConfigurationDescription",
    "AutoScalingTargetTrackingScalingPolicyConfigurationDescriptionDict",
    "AutoScalingTargetTrackingScalingPolicyConfigurationUpdate",
    "AutoScalingTargetTrackingScalingPolicyConfigurationUpdateDict",
    "BackupDescription",
    "BackupDescriptionDict",
    "BackupDetails",
    "BackupDetailsDict",
    "BackupInUseException",
    "BackupInUseExceptionDict",
    "BackupInUseExceptionError",
    "BackupInUseExceptionErrorDict",
    "BackupNotFoundException",
    "BackupNotFoundExceptionDict",
    "BackupNotFoundExceptionError",
    "BackupNotFoundExceptionErrorDict",
    "BackupSummary",
    "BackupSummaryDict",
    "BatchExecuteStatementInput",
    "BatchExecuteStatementInputDict",
    "BatchExecuteStatementOutput",
    "BatchExecuteStatementOutputDict",
    "BatchGetItemInput",
    "BatchGetItemInputDict",
    "BatchGetItemOutput",
    "BatchGetItemOutputDict",
    "BatchStatementError",
    "BatchStatementErrorDict",
    "BatchStatementRequest",
    "BatchStatementRequestDict",
    "BatchStatementResponse",
    "BatchStatementResponseDict",
    "BatchWriteItemInput",
    "BatchWriteItemInputDict",
    "BatchWriteItemOutput",
    "BatchWriteItemOutputDict",
    "BillingModeSummary",
    "BillingModeSummaryDict",
    "BulkOperationBytes",
    "BulkOperationBytesDict",
    "BulkOperationDescription",
    "BulkOperationDescriptionDict",
    "BulkOperationSummary",
    "BulkOperationSummaryDict",
    "BulkOperationTableDetail",
    "BulkOperationTableDetailDict",
    "BulkOperationUsage",
    "BulkOperationUsageDict",
    "BulkOperationVectorBytes",
    "BulkOperationVectorBytesDict",
    "CancelBulkOperationInput",
    "CancelBulkOperationInputDict",
    "CancelBulkOperationOutput",
    "CancelBulkOperationOutputDict",
    "Capacity",
    "CapacityDict",
    "Cluster",
    "ClusterAlreadyExistsFault",
    "ClusterAlreadyExistsFaultDict",
    "ClusterAlreadyExistsFaultError",
    "ClusterAlreadyExistsFaultErrorDict",
    "ClusterDict",
    "ClusterNotFoundFault",
    "ClusterNotFoundFaultDict",
    "ClusterNotFoundFaultError",
    "ClusterNotFoundFaultErrorDict",
    "Condition",
    "ConditionCheck",
    "ConditionCheckDict",
    "ConditionDict",
    "ConditionalCheckFailedException",
    "ConditionalCheckFailedExceptionDict",
    "ConditionalCheckFailedExceptionError",
    "ConditionalCheckFailedExceptionErrorDict",
    "ConsumedCapacity",
    "ConsumedCapacityDict",
    "ContinuousBackupsDescription",
    "ContinuousBackupsDescriptionDict",
    "ContinuousBackupsUnavailableException",
    "ContinuousBackupsUnavailableExceptionDict",
    "ContinuousBackupsUnavailableExceptionError",
    "ContinuousBackupsUnavailableExceptionErrorDict",
    "ContributorInsightsSummary",
    "ContributorInsightsSummaryDict",
    "CreateBackupInput",
    "CreateBackupInputDict",
    "CreateBackupOutput",
    "CreateBackupOutputDict",
    "CreateClusterRequest",
    "CreateClusterRequestDict",
    "CreateClusterResponse",
    "CreateClusterResponseDict",
    "CreateGlobalSecondaryIndexAction",
    "CreateGlobalSecondaryIndexActionDict",
    "CreateGlobalTableInput",
    "CreateGlobalTableInputDict",
    "CreateGlobalTableOutput",
    "CreateGlobalTableOutputDict",
    "CreateGlobalTableWitnessGroupMemberAction",
    "CreateGlobalTableWitnessGroupMemberActionDict",
    "CreateParameterGroupRequest",
    "CreateParameterGroupRequestDict",
    "CreateParameterGroupResponse",
    "CreateParameterGroupResponseDict",
    "CreateReplicaAction",
    "CreateReplicaActionDict",
    "CreateReplicationGroupMemberAction",
    "CreateReplicationGroupMemberActionDict",
    "CreateSubnetGroupRequest",
    "CreateSubnetGroupRequestDict",
    "CreateSubnetGroupResponse",
    "CreateSubnetGroupResponseDict",
    "CreateTableInput",
    "CreateTableInputDict",
    "CreateTableOutput",
    "CreateTableOutputDict",
    "CreateVectorIndexAction",
    "CreateVectorIndexActionDict",
    "CsvOptions",
    "CsvOptionsDict",
    "DaxEndpoint",
    "DaxEndpointDict",
    "DaxSseDescription",
    "DaxSseDescriptionDict",
    "DaxSseSpecification",
    "DaxSseSpecificationDict",
    "DaxTag",
    "DaxTagDict",
    "DecreaseReplicationFactorRequest",
    "DecreaseReplicationFactorRequestDict",
    "DecreaseReplicationFactorResponse",
    "DecreaseReplicationFactorResponseDict",
    "Delete",
    "DeleteBackupInput",
    "DeleteBackupInputDict",
    "DeleteBackupOutput",
    "DeleteBackupOutputDict",
    "DeleteClusterRequest",
    "DeleteClusterRequestDict",
    "DeleteClusterResponse",
    "DeleteClusterResponseDict",
    "DeleteDict",
    "DeleteGlobalSecondaryIndexAction",
    "DeleteGlobalSecondaryIndexActionDict",
    "DeleteGlobalTableWitnessGroupMemberAction",
    "DeleteGlobalTableWitnessGroupMemberActionDict",
    "DeleteItemInput",
    "DeleteItemInputDict",
    "DeleteItemOutput",
    "DeleteItemOutputDict",
    "DeleteParameterGroupRequest",
    "DeleteParameterGroupRequestDict",
    "DeleteParameterGroupResponse",
    "DeleteParameterGroupResponseDict",
    "DeleteReplicaAction",
    "DeleteReplicaActionDict",
    "DeleteReplicationGroupMemberAction",
    "DeleteReplicationGroupMemberActionDict",
    "DeleteRequest",
    "DeleteRequestDict",
    "DeleteResourcePolicyInput",
    "DeleteResourcePolicyInputDict",
    "DeleteResourcePolicyOutput",
    "DeleteResourcePolicyOutputDict",
    "DeleteSubnetGroupRequest",
    "DeleteSubnetGroupRequestDict",
    "DeleteSubnetGroupResponse",
    "DeleteSubnetGroupResponseDict",
    "DeleteTableInput",
    "DeleteTableInputDict",
    "DeleteTableOutput",
    "DeleteTableOutputDict",
    "DeleteVectorIndexAction",
    "DeleteVectorIndexActionDict",
    "DescribeBackupInput",
    "DescribeBackupInputDict",
    "DescribeBackupOutput",
    "DescribeBackupOutputDict",
    "DescribeBulkOperationInput",
    "DescribeBulkOperationInputDict",
    "DescribeBulkOperationOutput",
    "DescribeBulkOperationOutputDict",
    "DescribeClustersRequest",
    "DescribeClustersRequestDict",
    "DescribeClustersResponse",
    "DescribeClustersResponseDict",
    "DescribeContinuousBackupsInput",
    "DescribeContinuousBackupsInputDict",
    "DescribeContinuousBackupsOutput",
    "DescribeContinuousBackupsOutputDict",
    "DescribeContributorInsightsInput",
    "DescribeContributorInsightsInputDict",
    "DescribeContributorInsightsOutput",
    "DescribeContributorInsightsOutputDict",
    "DescribeDefaultParametersRequest",
    "DescribeDefaultParametersRequestDict",
    "DescribeDefaultParametersResponse",
    "DescribeDefaultParametersResponseDict",
    "DescribeEndpointsResponse",
    "DescribeEndpointsResponseDict",
    "DescribeEventsRequest",
    "DescribeEventsRequestDict",
    "DescribeEventsResponse",
    "DescribeEventsResponseDict",
    "DescribeExportInput",
    "DescribeExportInputDict",
    "DescribeExportOutput",
    "DescribeExportOutputDict",
    "DescribeGlobalTableInput",
    "DescribeGlobalTableInputDict",
    "DescribeGlobalTableOutput",
    "DescribeGlobalTableOutputDict",
    "DescribeGlobalTableSettingsInput",
    "DescribeGlobalTableSettingsInputDict",
    "DescribeGlobalTableSettingsOutput",
    "DescribeGlobalTableSettingsOutputDict",
    "DescribeImportInput",
    "DescribeImportInputDict",
    "DescribeImportOutput",
    "DescribeImportOutputDict",
    "DescribeKinesisStreamingDestinationInput",
    "DescribeKinesisStreamingDestinationInputDict",
    "DescribeKinesisStreamingDestinationOutput",
    "DescribeKinesisStreamingDestinationOutputDict",
    "DescribeLimitsOutput",
    "DescribeLimitsOutputDict",
    "DescribeParameterGroupsRequest",
    "DescribeParameterGroupsRequestDict",
    "DescribeParameterGroupsResponse",
    "DescribeParameterGroupsResponseDict",
    "DescribeParametersRequest",
    "DescribeParametersRequestDict",
    "DescribeParametersResponse",
    "DescribeParametersResponseDict",
    "DescribeStreamInput",
    "DescribeStreamInputDict",
    "DescribeStreamOutput",
    "DescribeStreamOutputDict",
    "DescribeSubnetGroupsRequest",
    "DescribeSubnetGroupsRequestDict",
    "DescribeSubnetGroupsResponse",
    "DescribeSubnetGroupsResponseDict",
    "DescribeTableInput",
    "DescribeTableInputDict",
    "DescribeTableOutput",
    "DescribeTableOutputDict",
    "DescribeTableReplicaAutoScalingInput",
    "DescribeTableReplicaAutoScalingInputDict",
    "DescribeTableReplicaAutoScalingOutput",
    "DescribeTableReplicaAutoScalingOutputDict",
    "DescribeTimeToLiveInput",
    "DescribeTimeToLiveInputDict",
    "DescribeTimeToLiveOutput",
    "DescribeTimeToLiveOutputDict",
    "DisassociateReplicationGroupMemberAction",
    "DisassociateReplicationGroupMemberActionDict",
    "EnableKinesisStreamingConfiguration",
    "EnableKinesisStreamingConfigurationDict",
    "Endpoint",
    "EndpointDict",
    "Event",
    "EventDict",
    "ExecuteStatementInput",
    "ExecuteStatementInputDict",
    "ExecuteStatementOutput",
    "ExecuteStatementOutputDict",
    "ExecuteTransactionInput",
    "ExecuteTransactionInputDict",
    "ExecuteTransactionOutput",
    "ExecuteTransactionOutputDict",
    "ExpectedAttributeValue",
    "ExpectedAttributeValueDict",
    "ExpiredIteratorException",
    "ExpiredIteratorExceptionDict",
    "ExpiredIteratorExceptionError",
    "ExpiredIteratorExceptionErrorDict",
    "ExportConflictException",
    "ExportConflictExceptionDict",
    "ExportConflictExceptionError",
    "ExportConflictExceptionErrorDict",
    "ExportDescription",
    "ExportDescriptionDict",
    "ExportNotFoundException",
    "ExportNotFoundExceptionDict",
    "ExportNotFoundExceptionError",
    "ExportNotFoundExceptionErrorDict",
    "ExportSummary",
    "ExportSummaryDict",
    "ExportTableToPointInTimeInput",
    "ExportTableToPointInTimeInputDict",
    "ExportTableToPointInTimeOutput",
    "ExportTableToPointInTimeOutputDict",
    "FailureException",
    "FailureExceptionDict",
    "FilterSpecification",
    "FilterSpecificationDict",
    "Get",
    "GetDict",
    "GetItemInput",
    "GetItemInputDict",
    "GetItemOutput",
    "GetItemOutputDict",
    "GetRecordsInput",
    "GetRecordsInputDict",
    "GetRecordsOutput",
    "GetRecordsOutputDict",
    "GetResourcePolicyInput",
    "GetResourcePolicyInputDict",
    "GetResourcePolicyOutput",
    "GetResourcePolicyOutputDict",
    "GetShardIteratorInput",
    "GetShardIteratorInputDict",
    "GetShardIteratorOutput",
    "GetShardIteratorOutputDict",
    "GlobalSecondaryIndex",
    "GlobalSecondaryIndexAutoScalingUpdate",
    "GlobalSecondaryIndexAutoScalingUpdateDict",
    "GlobalSecondaryIndexDescription",
    "GlobalSecondaryIndexDescriptionDict",
    "GlobalSecondaryIndexDict",
    "GlobalSecondaryIndexInfo",
    "GlobalSecondaryIndexInfoDict",
    "GlobalSecondaryIndexUpdate",
    "GlobalSecondaryIndexUpdateDict",
    "GlobalSecondaryIndexWarmThroughputDescription",
    "GlobalSecondaryIndexWarmThroughputDescriptionDict",
    "GlobalTable",
    "GlobalTableAlreadyExistsException",
    "GlobalTableAlreadyExistsExceptionDict",
    "GlobalTableAlreadyExistsExceptionError",
    "GlobalTableAlreadyExistsExceptionErrorDict",
    "GlobalTableDescription",
    "GlobalTableDescriptionDict",
    "GlobalTableDict",
    "GlobalTableGlobalSecondaryIndexSettingsUpdate",
    "GlobalTableGlobalSecondaryIndexSettingsUpdateDict",
    "GlobalTableNotFoundException",
    "GlobalTableNotFoundExceptionDict",
    "GlobalTableNotFoundExceptionError",
    "GlobalTableNotFoundExceptionErrorDict",
    "GlobalTableWitnessDescription",
    "GlobalTableWitnessDescriptionDict",
    "GlobalTableWitnessGroupUpdate",
    "GlobalTableWitnessGroupUpdateDict",
    "IdempotentParameterMismatchException",
    "IdempotentParameterMismatchExceptionDict",
    "IdempotentParameterMismatchExceptionError",
    "IdempotentParameterMismatchExceptionErrorDict",
    "Identity",
    "IdentityDict",
    "ImportConflictException",
    "ImportConflictExceptionDict",
    "ImportConflictExceptionError",
    "ImportConflictExceptionErrorDict",
    "ImportNotFoundException",
    "ImportNotFoundExceptionDict",
    "ImportNotFoundExceptionError",
    "ImportNotFoundExceptionErrorDict",
    "ImportSummary",
    "ImportSummaryDict",
    "ImportTableDescription",
    "ImportTableDescriptionAmazonDynamoDbTablesApi",
    "ImportTableDescriptionAmazonDynamoDbTablesApiDict",
    "ImportTableDescriptionDict",
    "ImportTableInput",
    "ImportTableInputDict",
    "ImportTableOutput",
    "ImportTableOutputDict",
    "IncreaseReplicationFactorRequest",
    "IncreaseReplicationFactorRequestDict",
    "IncreaseReplicationFactorResponse",
    "IncreaseReplicationFactorResponseDict",
    "IncrementalExportSpecification",
    "IncrementalExportSpecificationDict",
    "InputFormatOptions",
    "InputFormatOptionsDict",
    "InputS3Configuration",
    "InputS3ConfigurationDict",
    "InsufficientClusterCapacityFault",
    "InsufficientClusterCapacityFaultDict",
    "InsufficientClusterCapacityFaultError",
    "InsufficientClusterCapacityFaultErrorDict",
    "InternalServerError",
    "InternalServerErrorDict",
    "InternalServerErrorError",
    "InternalServerErrorErrorDict",
    "InvalidArnFault",
    "InvalidArnFaultDict",
    "InvalidArnFaultError",
    "InvalidArnFaultErrorDict",
    "InvalidClusterStateFault",
    "InvalidClusterStateFaultDict",
    "InvalidClusterStateFaultError",
    "InvalidClusterStateFaultErrorDict",
    "InvalidEndpointException",
    "InvalidEndpointExceptionDict",
    "InvalidEndpointExceptionError",
    "InvalidEndpointExceptionErrorDict",
    "InvalidParameterCombinationException",
    "InvalidParameterCombinationExceptionDict",
    "InvalidParameterCombinationExceptionError",
    "InvalidParameterCombinationExceptionErrorDict",
    "InvalidRestoreTimeException",
    "InvalidRestoreTimeExceptionDict",
    "InvalidRestoreTimeExceptionError",
    "InvalidRestoreTimeExceptionErrorDict",
    "InvalidSubnet",
    "InvalidSubnetDict",
    "InvalidSubnetError",
    "InvalidSubnetErrorDict",
    "ItemCollectionMetrics",
    "ItemCollectionMetricsDict",
    "ItemCollectionSizeLimitExceededException",
    "ItemCollectionSizeLimitExceededExceptionDict",
    "ItemCollectionSizeLimitExceededExceptionError",
    "ItemCollectionSizeLimitExceededExceptionErrorDict",
    "ItemResponse",
    "ItemResponseDict",
    "KeySchemaElement",
    "KeySchemaElementDict",
    "KeysAndAttributes",
    "KeysAndAttributesDict",
    "KinesisDataStreamDestination",
    "KinesisDataStreamDestinationDict",
    "KinesisStreamingDestinationInput",
    "KinesisStreamingDestinationInputDict",
    "KinesisStreamingDestinationOutput",
    "KinesisStreamingDestinationOutputDict",
    "LimitExceededException",
    "LimitExceededExceptionDict",
    "LimitExceededExceptionError",
    "LimitExceededExceptionErrorDict",
    "ListBackupsInput",
    "ListBackupsInputDict",
    "ListBackupsOutput",
    "ListBackupsOutputDict",
    "ListBulkOperationsInput",
    "ListBulkOperationsInputDict",
    "ListBulkOperationsOutput",
    "ListBulkOperationsOutputDict",
    "ListContributorInsightsInput",
    "ListContributorInsightsInputDict",
    "ListContributorInsightsOutput",
    "ListContributorInsightsOutputDict",
    "ListExportsInput",
    "ListExportsInputDict",
    "ListExportsOutput",
    "ListExportsOutputDict",
    "ListGlobalTablesInput",
    "ListGlobalTablesInputDict",
    "ListGlobalTablesOutput",
    "ListGlobalTablesOutputDict",
    "ListImportsInput",
    "ListImportsInputDict",
    "ListImportsOutput",
    "ListImportsOutputDict",
    "ListStreamsInput",
    "ListStreamsInputDict",
    "ListStreamsOutput",
    "ListStreamsOutputDict",
    "ListTablesInput",
    "ListTablesInputDict",
    "ListTablesOutput",
    "ListTablesOutputDict",
    "ListTagsOfResourceInput",
    "ListTagsOfResourceInputDict",
    "ListTagsOfResourceOutput",
    "ListTagsOfResourceOutputDict",
    "ListTagsRequest",
    "ListTagsRequestDict",
    "ListTagsResponse",
    "ListTagsResponseDict",
    "LocalSecondaryIndex",
    "LocalSecondaryIndexDescription",
    "LocalSecondaryIndexDescriptionDict",
    "LocalSecondaryIndexDict",
    "LocalSecondaryIndexInfo",
    "LocalSecondaryIndexInfoDict",
    "Node",
    "NodeDict",
    "NodeTypeSpecificValue",
    "NodeTypeSpecificValueDict",
    "NotificationConfiguration",
    "NotificationConfigurationDict",
    "OnDemandThroughput",
    "OnDemandThroughputDict",
    "OnDemandThroughputOverride",
    "OnDemandThroughputOverrideDict",
    "OutputS3Configuration",
    "OutputS3ConfigurationDict",
    "Parameter",
    "ParameterDict",
    "ParameterGroup",
    "ParameterGroupDict",
    "ParameterGroupNotFoundFault",
    "ParameterGroupNotFoundFaultDict",
    "ParameterGroupNotFoundFaultError",
    "ParameterGroupNotFoundFaultErrorDict",
    "ParameterGroupStatus",
    "ParameterGroupStatusDict",
    "ParameterNameValue",
    "ParameterNameValueDict",
    "ParameterizedStatement",
    "ParameterizedStatementDict",
    "PointInTimeRecoveryDescription",
    "PointInTimeRecoveryDescriptionDict",
    "PointInTimeRecoverySpecification",
    "PointInTimeRecoverySpecificationDict",
    "PolicyNotFoundException",
    "PolicyNotFoundExceptionDict",
    "PolicyNotFoundExceptionError",
    "PolicyNotFoundExceptionErrorDict",
    "Projection",
    "ProjectionDict",
    "ProvisionedThroughput",
    "ProvisionedThroughputDescription",
    "ProvisionedThroughputDescriptionDict",
    "ProvisionedThroughputDict",
    "ProvisionedThroughputExceededException",
    "ProvisionedThroughputExceededExceptionDict",
    "ProvisionedThroughputExceededExceptionError",
    "ProvisionedThroughputExceededExceptionErrorDict",
    "ProvisionedThroughputOverride",
    "ProvisionedThroughputOverrideDict",
    "Put",
    "PutDict",
    "PutItemInput",
    "PutItemInputDict",
    "PutItemOutput",
    "PutItemOutputDict",
    "PutRequest",
    "PutRequestDict",
    "PutResourcePolicyInput",
    "PutResourcePolicyInputDict",
    "PutResourcePolicyOutput",
    "PutResourcePolicyOutputDict",
    "QueryInput",
    "QueryInputDict",
    "QueryOutput",
    "QueryOutputDict",
    "RebootNodeRequest",
    "RebootNodeRequestDict",
    "RebootNodeResponse",
    "RebootNodeResponseDict",
    "Record",
    "RecordDict",
    "Replica",
    "ReplicaAutoScalingDescription",
    "ReplicaAutoScalingDescriptionDict",
    "ReplicaAutoScalingUpdate",
    "ReplicaAutoScalingUpdateDict",
    "ReplicaDescription",
    "ReplicaDescriptionAmazonDynamoDbTablesApi",
    "ReplicaDescriptionAmazonDynamoDbTablesApiDict",
    "ReplicaDescriptionDict",
    "ReplicaDict",
    "ReplicaGlobalSecondaryIndex",
    "ReplicaGlobalSecondaryIndexAutoScalingDescription",
    "ReplicaGlobalSecondaryIndexAutoScalingDescriptionDict",
    "ReplicaGlobalSecondaryIndexAutoScalingUpdate",
    "ReplicaGlobalSecondaryIndexAutoScalingUpdateDict",
    "ReplicaGlobalSecondaryIndexDescription",
    "ReplicaGlobalSecondaryIndexDescriptionDict",
    "ReplicaGlobalSecondaryIndexDict",
    "ReplicaGlobalSecondaryIndexSettingsDescription",
    "ReplicaGlobalSecondaryIndexSettingsDescriptionDict",
    "ReplicaGlobalSecondaryIndexSettingsUpdate",
    "ReplicaGlobalSecondaryIndexSettingsUpdateDict",
    "ReplicaSettingsDescription",
    "ReplicaSettingsDescriptionDict",
    "ReplicaSettingsUpdate",
    "ReplicaSettingsUpdateDict",
    "ReplicaUpdate",
    "ReplicaUpdateDict",
    "ReplicationGroupUpdate",
    "ReplicationGroupUpdateDict",
    "RequestLimitExceeded",
    "RequestLimitExceededDict",
    "RequestLimitExceededError",
    "RequestLimitExceededErrorDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "RestoreSummary",
    "RestoreSummaryDict",
    "RestoreTableFromBackupInput",
    "RestoreTableFromBackupInputDict",
    "RestoreTableFromBackupOutput",
    "RestoreTableFromBackupOutputDict",
    "RestoreTableToPointInTimeInput",
    "RestoreTableToPointInTimeInputDict",
    "RestoreTableToPointInTimeOutput",
    "RestoreTableToPointInTimeOutputDict",
    "S3BucketSource",
    "S3BucketSourceDict",
    "ScanInput",
    "ScanInputDict",
    "ScanOutput",
    "ScanOutputDict",
    "SearchResultItem",
    "SearchResultItemDict",
    "SearchSchemaElement",
    "SearchSchemaElementDict",
    "SearchVectorsInput",
    "SearchVectorsInputDict",
    "SearchVectorsOutput",
    "SearchVectorsOutputDict",
    "SecurityGroupMembership",
    "SecurityGroupMembershipDict",
    "SequenceNumberRange",
    "SequenceNumberRangeDict",
    "ServiceLinkedRoleNotFoundFault",
    "ServiceLinkedRoleNotFoundFaultDict",
    "ServiceLinkedRoleNotFoundFaultError",
    "ServiceLinkedRoleNotFoundFaultErrorDict",
    "Shard",
    "ShardDict",
    "ShardFilter",
    "ShardFilterDict",
    "SourceTableDetails",
    "SourceTableDetailsDict",
    "SourceTableFeatureDetails",
    "SourceTableFeatureDetailsDict",
    "SseDescription",
    "SseDescriptionAmazonDynamoDbTablesApi",
    "SseDescriptionAmazonDynamoDbTablesApiDict",
    "SseDescriptionDict",
    "SseSpecification",
    "SseSpecificationDict",
    "StartBulkPutItemsInput",
    "StartBulkPutItemsInputDict",
    "StartBulkPutItemsOutput",
    "StartBulkPutItemsOutputDict",
    "Stream",
    "StreamDescription",
    "StreamDescriptionDict",
    "StreamDict",
    "StreamRecord",
    "StreamRecordDict",
    "StreamSpecification",
    "StreamSpecificationDict",
    "Subnet",
    "SubnetDict",
    "SubnetGroup",
    "SubnetGroupDict",
    "SubnetGroupNotFoundFault",
    "SubnetGroupNotFoundFaultDict",
    "SubnetGroupNotFoundFaultError",
    "SubnetGroupNotFoundFaultErrorDict",
    "TableAutoScalingDescription",
    "TableAutoScalingDescriptionDict",
    "TableClassSummary",
    "TableClassSummaryAmazonDynamoDbTablesApi",
    "TableClassSummaryAmazonDynamoDbTablesApiDict",
    "TableClassSummaryDict",
    "TableCreationParameters",
    "TableCreationParametersAmazonDynamoDbTablesApi",
    "TableCreationParametersAmazonDynamoDbTablesApiDict",
    "TableCreationParametersDict",
    "TableDescription",
    "TableDescriptionDict",
    "TableNotFoundException",
    "TableNotFoundExceptionDict",
    "TableNotFoundExceptionError",
    "TableNotFoundExceptionErrorDict",
    "TableWarmThroughputDescription",
    "TableWarmThroughputDescriptionDict",
    "TagModel",
    "TagModelDict",
    "TagResourceInput",
    "TagResourceInputDict",
    "ThrottlingReason",
    "ThrottlingReasonDict",
    "TimeToLiveDescription",
    "TimeToLiveDescriptionDict",
    "TimeToLiveSpecification",
    "TimeToLiveSpecificationDict",
    "TransactGetItem",
    "TransactGetItemDict",
    "TransactGetItemsInput",
    "TransactGetItemsInputDict",
    "TransactGetItemsOutput",
    "TransactGetItemsOutputDict",
    "TransactWriteItem",
    "TransactWriteItemDict",
    "TransactWriteItemsInput",
    "TransactWriteItemsInputAmazonDynamoDbTransactionsApi",
    "TransactWriteItemsInputAmazonDynamoDbTransactionsApiDict",
    "TransactWriteItemsInputDict",
    "TransactWriteItemsOutput",
    "TransactWriteItemsOutputDict",
    "UntagResourceInput",
    "UntagResourceInputDict",
    "Update",
    "UpdateClusterRequest",
    "UpdateClusterRequestDict",
    "UpdateClusterResponse",
    "UpdateClusterResponseDict",
    "UpdateContinuousBackupsInput",
    "UpdateContinuousBackupsInputDict",
    "UpdateContinuousBackupsOutput",
    "UpdateContinuousBackupsOutputDict",
    "UpdateContributorInsightsInput",
    "UpdateContributorInsightsInputDict",
    "UpdateContributorInsightsOutput",
    "UpdateContributorInsightsOutputDict",
    "UpdateDict",
    "UpdateGlobalSecondaryIndexAction",
    "UpdateGlobalSecondaryIndexActionDict",
    "UpdateGlobalTableInput",
    "UpdateGlobalTableInputDict",
    "UpdateGlobalTableOutput",
    "UpdateGlobalTableOutputDict",
    "UpdateGlobalTableSettingsInput",
    "UpdateGlobalTableSettingsInputDict",
    "UpdateGlobalTableSettingsOutput",
    "UpdateGlobalTableSettingsOutputDict",
    "UpdateItemInput",
    "UpdateItemInputDict",
    "UpdateItemOutput",
    "UpdateItemOutputDict",
    "UpdateKinesisStreamingConfiguration",
    "UpdateKinesisStreamingConfigurationDict",
    "UpdateKinesisStreamingDestinationInput",
    "UpdateKinesisStreamingDestinationInputDict",
    "UpdateKinesisStreamingDestinationOutput",
    "UpdateKinesisStreamingDestinationOutputDict",
    "UpdateParameterGroupRequest",
    "UpdateParameterGroupRequestDict",
    "UpdateParameterGroupResponse",
    "UpdateParameterGroupResponseDict",
    "UpdateReplicationGroupMemberAction",
    "UpdateReplicationGroupMemberActionDict",
    "UpdateSubnetGroupRequest",
    "UpdateSubnetGroupRequestDict",
    "UpdateSubnetGroupResponse",
    "UpdateSubnetGroupResponseDict",
    "UpdateTableInput",
    "UpdateTableInputDict",
    "UpdateTableOutput",
    "UpdateTableOutputDict",
    "UpdateTableReplicaAutoScalingInput",
    "UpdateTableReplicaAutoScalingInputDict",
    "UpdateTableReplicaAutoScalingOutput",
    "UpdateTableReplicaAutoScalingOutputDict",
    "UpdateTimeToLiveInput",
    "UpdateTimeToLiveInputDict",
    "UpdateTimeToLiveOutput",
    "UpdateTimeToLiveOutputDict",
    "VectorAttributeDefinition",
    "VectorAttributeDefinitionDict",
    "VectorCapacity",
    "VectorCapacityDict",
    "VectorIndex",
    "VectorIndexDescription",
    "VectorIndexDescriptionAmazonDynamoDbTablesApi",
    "VectorIndexDescriptionAmazonDynamoDbTablesApiDict",
    "VectorIndexDescriptionDict",
    "VectorIndexDict",
    "VectorIndexInfo",
    "VectorIndexInfoDict",
    "VectorIndexUpdate",
    "VectorIndexUpdateDict",
    "WarmThroughput",
    "WarmThroughputDict",
    "WriteRequest",
    "WriteRequestDict",
]

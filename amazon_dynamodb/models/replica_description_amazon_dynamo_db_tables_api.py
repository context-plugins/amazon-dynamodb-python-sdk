from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.global_table_settings_replication_mode_replica_description import (
    GlobalTableSettingsReplicationModeReplicaDescriptionOrStr,
)
from .enums.replica_status import ReplicaStatusOrStr
from .on_demand_throughput_override import OnDemandThroughputOverride, OnDemandThroughputOverrideDict
from .provisioned_throughput_override import ProvisionedThroughputOverride, ProvisionedThroughputOverrideDict
from .replica_global_secondary_index_description import (
    ReplicaGlobalSecondaryIndexDescription,
    ReplicaGlobalSecondaryIndexDescriptionDict,
)
from .table_class_summary_amazon_dynamo_db_tables_api import (
    TableClassSummaryAmazonDynamoDbTablesApi,
    TableClassSummaryAmazonDynamoDbTablesApiDict,
)
from .table_warm_throughput_description import TableWarmThroughputDescription, TableWarmThroughputDescriptionDict


class ReplicaDescriptionAmazonDynamoDbTablesApi(SdkBaseModel):
    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The name of the Region."""

    replica_status: Optional[ReplicaStatusOrStr] = Field(default=UNSET, alias="ReplicaStatus")
    """The current state of the replica: CREATING - The replica is being created. UPDATING - The replica is being
    updated. DELETING - The replica is being deleted. ACTIVE - The replica is ready for use. REGION_DISABLED - The
    replica is inaccessible because the Amazon Web Services Region has been disabled. If the Amazon Web Services Region
    remains inaccessible for more than 20 hours, DynamoDB will remove this replica from the replication group. The
    replica will not be deleted and replication will stop from and to this region. INACCESSIBLE_ENCRYPTION_CREDENTIALS -
    The KMS key used to encrypt the table"""

    replica_arn: Optional[str] = Field(default=UNSET, alias="ReplicaArn")
    """The Amazon Resource Name (ARN) of the global table replica."""

    replica_status_description: Optional[str] = Field(default=UNSET, alias="ReplicaStatusDescription")
    """Detailed information about the replica status."""

    replica_status_percent_progress: Optional[str] = Field(default=UNSET, alias="ReplicaStatusPercentProgress")
    """Specifies the progress of a Create, Update, or Delete action on the replica as a percentage."""

    kms_master_key_id: Optional[str] = Field(default=UNSET, alias="KMSMasterKeyId")
    """The KMS key of the replica that will be used for KMS encryption."""

    provisioned_throughput_override: Optional[ProvisionedThroughputOverride] = Field(
        default=UNSET, alias="ProvisionedThroughputOverride"
    )
    on_demand_throughput_override: Optional[OnDemandThroughputOverride] = Field(
        default=UNSET, alias="OnDemandThroughputOverride"
    )
    warm_throughput: Optional[TableWarmThroughputDescription] = Field(default=UNSET, alias="WarmThroughput")
    global_secondary_indexes: Optional[list[ReplicaGlobalSecondaryIndexDescription]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexes"
    )
    """Replica-specific global secondary index settings."""

    replica_inaccessible_date_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ReplicaInaccessibleDateTime"
    )
    """The time at which the replica was first detected as inaccessible. To determine cause of inaccessibility check the
    ReplicaStatus property."""

    replica_table_class_summary: Optional[TableClassSummaryAmazonDynamoDbTablesApi] = Field(
        default=UNSET, alias="ReplicaTableClassSummary"
    )
    global_table_settings_replication_mode: Optional[GlobalTableSettingsReplicationModeReplicaDescriptionOrStr] = Field(
        default=UNSET, alias="GlobalTableSettingsReplicationMode"
    )
    """Indicates one of the settings synchronization modes for the global table replica: ENABLED: Indicates that the
    settings synchronization mode for the global table replica is enabled. DISABLED: Indicates that the settings
    synchronization mode for the global table replica is disabled. ENABLED_WITH_OVERRIDES: This mode is set by default
    for a same account global table. Indicates that certain global table settings can be overridden."""


class ReplicaDescriptionAmazonDynamoDbTablesApiDict(TypedDict):
    region_name: NotRequired[str]
    replica_status: NotRequired[ReplicaStatusOrStr]
    replica_arn: NotRequired[str]
    replica_status_description: NotRequired[str]
    replica_status_percent_progress: NotRequired[str]
    kms_master_key_id: NotRequired[str]
    provisioned_throughput_override: NotRequired[ProvisionedThroughputOverrideDict]
    on_demand_throughput_override: NotRequired[OnDemandThroughputOverrideDict]
    warm_throughput: NotRequired[TableWarmThroughputDescriptionDict]
    global_secondary_indexes: NotRequired[list[ReplicaGlobalSecondaryIndexDescriptionDict]]
    replica_inaccessible_date_time: NotRequired[RFC3339DateTime]
    replica_table_class_summary: NotRequired[TableClassSummaryAmazonDynamoDbTablesApiDict]
    global_table_settings_replication_mode: NotRequired[GlobalTableSettingsReplicationModeReplicaDescriptionOrStr]

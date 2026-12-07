from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_definition import AttributeDefinition, AttributeDefinitionDict
from .enums.billing_mode_update_table_input import BillingModeUpdateTableInputOrStr
from .enums.global_table_settings_replication_mode_update_table_input import (
    GlobalTableSettingsReplicationModeUpdateTableInputOrStr,
)
from .enums.multi_region_consistency_update_table_input import MultiRegionConsistencyUpdateTableInputOrStr
from .enums.table_class_update_table_input import TableClassUpdateTableInputOrStr
from .global_secondary_index_update import GlobalSecondaryIndexUpdate, GlobalSecondaryIndexUpdateDict
from .global_table_witness_group_update import GlobalTableWitnessGroupUpdate, GlobalTableWitnessGroupUpdateDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict
from .replication_group_update import ReplicationGroupUpdate, ReplicationGroupUpdateDict
from .sse_specification import SseSpecification, SseSpecificationDict
from .stream_specification import StreamSpecification, StreamSpecificationDict
from .vector_index_update import VectorIndexUpdate, VectorIndexUpdateDict
from .warm_throughput import WarmThroughput, WarmThroughputDict


class UpdateTableInput(SdkBaseModel):
    attribute_definitions: Optional[list[AttributeDefinition]] = Field(default=UNSET, alias="AttributeDefinitions")
    """An array of attributes that describe the key schema for the table and indexes. If you are adding a new global
    secondary index to the table, AttributeDefinitions must include the key element(s) of the new index."""

    table_name: str = Field(alias="TableName")
    """The name of the table to be updated. You can also provide the Amazon Resource Name (ARN) of the table in this
    parameter."""

    billing_mode: Optional[BillingModeUpdateTableInputOrStr] = Field(default=UNSET, alias="BillingMode")
    """Controls how you are charged for read and write throughput and how you manage capacity. When switching from
    pay-per-request to provisioned capacity, initial provisioned capacity values must be set. The initial provisioned
    capacity values are estimated based on the consumed read and write capacity of your table and global secondary
    indexes over the past 30 minutes. PAY_PER_REQUEST - We recommend using PAY_PER_REQUEST for most DynamoDB workloads.
    PAY_PER_REQUEST sets the billing mode to On-demand capacity mode. PROVISIONED - We recommend using PROVISIONED for
    steady workloads with predictable gr"""

    provisioned_throughput: Optional[ProvisionedThroughput] = Field(default=UNSET, alias="ProvisionedThroughput")
    global_secondary_index_updates: Optional[list[GlobalSecondaryIndexUpdate]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexUpdates"
    )
    """An array of one or more global secondary indexes for the table. For each index in the array, you can request one
    action: Create - add a new global secondary index to the table. Update - modify the provisioned throughput settings
    of an existing global secondary index. Delete - remove a global secondary index from the table. You can create or
    delete only one global secondary index per UpdateTable operation. For more information, see Managing Global
    Secondary Indexes in the Amazon DynamoDB Developer Guide."""

    stream_specification: Optional[StreamSpecification] = Field(default=UNSET, alias="StreamSpecification")
    sse_specification: Optional[SseSpecification] = Field(default=UNSET, alias="SSESpecification")
    replica_updates: Optional[list[ReplicationGroupUpdate]] = Field(default=UNSET, alias="ReplicaUpdates")
    """A list of replica update actions (create, delete, update, or disassociate) for the table."""

    table_class: Optional[TableClassUpdateTableInputOrStr] = Field(default=UNSET, alias="TableClass")
    """The table class of the table to be updated. Valid values are STANDARD and STANDARD_INFREQUENT_ACCESS."""

    deletion_protection_enabled: Optional[bool] = Field(default=UNSET, alias="DeletionProtectionEnabled")
    """Indicates whether deletion protection is to be enabled (true) or disabled (false) on the table."""

    multi_region_consistency: Optional[MultiRegionConsistencyUpdateTableInputOrStr] = Field(
        default=UNSET, alias="MultiRegionConsistency"
    )
    """Specifies the consistency mode for a new global table. This parameter is only valid when you create a global
    table by specifying one or more Create actions in the ReplicaUpdates action list. You can specify one of the
    following consistency modes: EVENTUAL: Configures a new global table for multi-Region eventual consistency (MREC).
    This is the default consistency mode for global tables. STRONG: Configures a new global table for multi-Region
    strong consistency (MRSC). If you don't specify this field, the global table consistency mode defaults to EVENTUAL.
    For more information about global tables"""

    global_table_witness_updates: Optional[list[GlobalTableWitnessGroupUpdate]] = Field(
        default=UNSET, alias="GlobalTableWitnessUpdates"
    )
    """A list of witness updates for a MRSC global table. A witness provides a cost-effective alternative to a full
    replica in a MRSC global table by maintaining replicated change data written to global table replicas. You cannot
    perform read or write operations on a witness. For each witness, you can request one action: Create - add a new
    witness to the global table. Delete - remove a witness from the global table. You can create or delete only one
    witness per UpdateTable operation. For more information, see Multi-Region strong consistency (MRSC) in the Amazon
    DynamoDB Developer Guide"""

    on_demand_throughput: Optional[OnDemandThroughput] = Field(default=UNSET, alias="OnDemandThroughput")
    warm_throughput: Optional[WarmThroughput] = Field(default=UNSET, alias="WarmThroughput")
    global_table_settings_replication_mode: Optional[GlobalTableSettingsReplicationModeUpdateTableInputOrStr] = Field(
        default=UNSET, alias="GlobalTableSettingsReplicationMode"
    )
    """Controls the settings replication mode for a global table replica. This attribute can be defined using
    UpdateTable operation only on a regional table with values: ENABLED: Defines settings replication on a regional
    table to be used as a source table for creating Multi-Account Global Table. DISABLED: Remove settings replication on
    a regional table. Settings replication needs to be defined to ENABLED again in order to create a Multi-Account
    Global Table using this table."""

    disassociation_protection_enabled: Optional[bool] = Field(default=UNSET, alias="DisassociationProtectionEnabled")
    """Specifies whether disassociation protection is enabled (true) or disabled (false) for the local replica of a
    multi-Region eventual consistency (MREC) global table using Version 2019.11.21. Disassociation protection is enabled
    by default. If you omit this parameter, the existing setting is unchanged. This setting is independent of
    DeletionProtectionEnabled. You can't combine this change with any other change in the same UpdateTable request."""

    vector_index_updates: Optional[list[VectorIndexUpdate]] = Field(default=UNSET, alias="VectorIndexUpdates")
    """A list of vector indexes to be added to or removed from the table. You can add or remove one vector index for
    each UpdateTable operation. To add a vector index, specify IndexName, VectorAttribute, Dimensions, DistanceFunction,
    and Projection. To remove a vector index, specify only the IndexName."""


class UpdateTableInputDict(TypedDict):
    attribute_definitions: NotRequired[list[AttributeDefinitionDict]]
    table_name: str
    billing_mode: NotRequired[BillingModeUpdateTableInputOrStr]
    provisioned_throughput: NotRequired[ProvisionedThroughputDict]
    global_secondary_index_updates: NotRequired[list[GlobalSecondaryIndexUpdateDict]]
    stream_specification: NotRequired[StreamSpecificationDict]
    sse_specification: NotRequired[SseSpecificationDict]
    replica_updates: NotRequired[list[ReplicationGroupUpdateDict]]
    table_class: NotRequired[TableClassUpdateTableInputOrStr]
    deletion_protection_enabled: NotRequired[bool]
    multi_region_consistency: NotRequired[MultiRegionConsistencyUpdateTableInputOrStr]
    global_table_witness_updates: NotRequired[list[GlobalTableWitnessGroupUpdateDict]]
    on_demand_throughput: NotRequired[OnDemandThroughputDict]
    warm_throughput: NotRequired[WarmThroughputDict]
    global_table_settings_replication_mode: NotRequired[GlobalTableSettingsReplicationModeUpdateTableInputOrStr]
    disassociation_protection_enabled: NotRequired[bool]
    vector_index_updates: NotRequired[list[VectorIndexUpdateDict]]

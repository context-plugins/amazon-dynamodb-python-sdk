from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.table_class_override import TableClassOverrideOrStr
from .on_demand_throughput_override import OnDemandThroughputOverride, OnDemandThroughputOverrideDict
from .provisioned_throughput_override import ProvisionedThroughputOverride, ProvisionedThroughputOverrideDict
from .replica_global_secondary_index import ReplicaGlobalSecondaryIndex, ReplicaGlobalSecondaryIndexDict


class CreateReplicationGroupMemberAction(SdkBaseModel):
    region_name: str = Field(alias="RegionName")
    """The Region where the new replica will be created."""

    kms_master_key_id: Optional[str] = Field(default=UNSET, alias="KMSMasterKeyId")
    """The KMS key that should be used for KMS encryption in the new replica. To specify a key, use its key ID, Amazon
    Resource Name (ARN), alias name, or alias ARN. Note that you should only provide this parameter if the key is
    different from the default DynamoDB KMS key alias/aws/dynamodb."""

    provisioned_throughput_override: Optional[ProvisionedThroughputOverride] = Field(
        default=UNSET, alias="ProvisionedThroughputOverride"
    )
    on_demand_throughput_override: Optional[OnDemandThroughputOverride] = Field(
        default=UNSET, alias="OnDemandThroughputOverride"
    )
    global_secondary_indexes: Optional[list[ReplicaGlobalSecondaryIndex]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexes"
    )
    """Replica-specific global secondary index settings."""

    table_class_override: Optional[TableClassOverrideOrStr] = Field(default=UNSET, alias="TableClassOverride")
    """Replica-specific table class. If not specified, uses the source table's table class."""


class CreateReplicationGroupMemberActionDict(TypedDict):
    region_name: str
    kms_master_key_id: NotRequired[str]
    provisioned_throughput_override: NotRequired[ProvisionedThroughputOverrideDict]
    on_demand_throughput_override: NotRequired[OnDemandThroughputOverrideDict]
    global_secondary_indexes: NotRequired[list[ReplicaGlobalSecondaryIndexDict]]
    table_class_override: NotRequired[TableClassOverrideOrStr]

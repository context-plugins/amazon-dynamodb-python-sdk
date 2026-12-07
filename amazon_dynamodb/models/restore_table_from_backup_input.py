from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.billing_mode_override import BillingModeOverrideOrStr
from .global_secondary_index import GlobalSecondaryIndex, GlobalSecondaryIndexDict
from .local_secondary_index import LocalSecondaryIndex, LocalSecondaryIndexDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict
from .sse_specification import SseSpecification, SseSpecificationDict
from .vector_index import VectorIndex, VectorIndexDict


class RestoreTableFromBackupInput(SdkBaseModel):
    target_table_name: str = Field(alias="TargetTableName")
    """The name of the new table to which the backup must be restored."""

    backup_arn: str = Field(alias="BackupArn")
    """The Amazon Resource Name (ARN) associated with the backup."""

    billing_mode_override: Optional[BillingModeOverrideOrStr] = Field(default=UNSET, alias="BillingModeOverride")
    """The billing mode of the restored table."""

    global_secondary_index_override: Optional[list[GlobalSecondaryIndex]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexOverride"
    )
    """List of global secondary indexes for the restored table. The indexes provided should match existing secondary
    indexes. You can choose to exclude some or all of the indexes at the time of restore."""

    local_secondary_index_override: Optional[list[LocalSecondaryIndex]] = Field(
        default=UNSET, alias="LocalSecondaryIndexOverride"
    )
    """List of local secondary indexes for the restored table. The indexes provided should match existing secondary
    indexes. You can choose to exclude some or all of the indexes at the time of restore."""

    provisioned_throughput_override: Optional[ProvisionedThroughput] = Field(
        default=UNSET, alias="ProvisionedThroughputOverride"
    )
    on_demand_throughput_override: Optional[OnDemandThroughput] = Field(
        default=UNSET, alias="OnDemandThroughputOverride"
    )
    sse_specification_override: Optional[SseSpecification] = Field(default=UNSET, alias="SSESpecificationOverride")
    vector_index_override: Optional[list[VectorIndex]] = Field(default=UNSET, alias="VectorIndexOverride")
    """The vector indexes for the restored table. If not specified, all vector indexes from the backup are restored. The
    indexes provided must match existing vector indexes from the backup. You can choose to exclude some or all of the
    vector indexes at the time of restore."""


class RestoreTableFromBackupInputDict(TypedDict):
    target_table_name: str
    backup_arn: str
    billing_mode_override: NotRequired[BillingModeOverrideOrStr]
    global_secondary_index_override: NotRequired[list[GlobalSecondaryIndexDict]]
    local_secondary_index_override: NotRequired[list[LocalSecondaryIndexDict]]
    provisioned_throughput_override: NotRequired[ProvisionedThroughputDict]
    on_demand_throughput_override: NotRequired[OnDemandThroughputDict]
    sse_specification_override: NotRequired[SseSpecificationDict]
    vector_index_override: NotRequired[list[VectorIndexDict]]

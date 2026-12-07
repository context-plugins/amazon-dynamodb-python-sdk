from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.billing_mode_override import BillingModeOverrideOrStr
from .global_secondary_index import GlobalSecondaryIndex, GlobalSecondaryIndexDict
from .local_secondary_index import LocalSecondaryIndex, LocalSecondaryIndexDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict
from .sse_specification import SseSpecification, SseSpecificationDict
from .vector_index import VectorIndex, VectorIndexDict


class RestoreTableToPointInTimeInput(SdkBaseModel):
    source_table_arn: Optional[str] = Field(default=UNSET, alias="SourceTableArn")
    """The DynamoDB table that will be restored. This value is an Amazon Resource Name (ARN)."""

    source_table_name: Optional[str] = Field(default=UNSET, alias="SourceTableName")
    """Name of the source table that is being restored."""

    target_table_name: str = Field(alias="TargetTableName")
    """The name of the new table to which it must be restored to."""

    use_latest_restorable_time: Optional[bool] = Field(default=UNSET, alias="UseLatestRestorableTime")
    """Restore the table to the latest possible time. LatestRestorableDateTime is typically 5 minutes before the current
    time."""

    restore_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RestoreDateTime")
    """Time in the past to restore the table to."""

    billing_mode_override: Optional[BillingModeOverrideOrStr] = Field(default=UNSET, alias="BillingModeOverride")
    """The billing mode of the restored table."""

    global_secondary_index_override: Optional[list[GlobalSecondaryIndex]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexOverride"
    )
    """List of global secondary indexes for the restored table. The indexes provided should match existing secondary
    indexes. You can choose to exclude some or all of the indexes at the time of restore. The WarmThroughput setting is
    not supported on global secondary indexes when you use RestoreTableToPointInTime. Although WarmThroughput appears in
    the shared index definition, including it in a GlobalSecondaryIndexOverride entry causes the request to fail with a
    validation error."""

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
    """The vector indexes for the restored table. If not specified, all vector indexes from the source table are
    restored. The indexes provided must match existing vector indexes from the source table. You can choose to exclude
    some or all of the vector indexes at the time of restore."""


class RestoreTableToPointInTimeInputDict(TypedDict):
    source_table_arn: NotRequired[str]
    source_table_name: NotRequired[str]
    target_table_name: str
    use_latest_restorable_time: NotRequired[bool]
    restore_date_time: NotRequired[RFC3339DateTime]
    billing_mode_override: NotRequired[BillingModeOverrideOrStr]
    global_secondary_index_override: NotRequired[list[GlobalSecondaryIndexDict]]
    local_secondary_index_override: NotRequired[list[LocalSecondaryIndexDict]]
    provisioned_throughput_override: NotRequired[ProvisionedThroughputDict]
    on_demand_throughput_override: NotRequired[OnDemandThroughputDict]
    sse_specification_override: NotRequired[SseSpecificationDict]
    vector_index_override: NotRequired[list[VectorIndexDict]]

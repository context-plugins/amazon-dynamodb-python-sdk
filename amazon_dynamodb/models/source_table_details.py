from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.billing_mode import BillingModeOrStr
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict


class SourceTableDetails(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table for which the backup was created."""

    table_id: str = Field(alias="TableId")
    """Unique identifier for the table for which the backup was created."""

    table_arn: Optional[str] = Field(default=UNSET, alias="TableArn")
    """ARN of the table for which backup was created."""

    table_size_bytes: Optional[int] = Field(default=UNSET, alias="TableSizeBytes")
    """Size of the table in bytes. Note that this is an approximate value."""

    key_schema: list[KeySchemaElement] = Field(alias="KeySchema")
    """Schema of the table."""

    table_creation_date_time: RFC3339DateTime = Field(alias="TableCreationDateTime")
    """Time when the source table was created."""

    provisioned_throughput: ProvisionedThroughput = Field(alias="ProvisionedThroughput")
    on_demand_throughput: Optional[OnDemandThroughput] = Field(default=UNSET, alias="OnDemandThroughput")
    item_count: Optional[int] = Field(default=UNSET, alias="ItemCount")
    """Number of items in the table. Note that this is an approximate value."""

    billing_mode: Optional[BillingModeOrStr] = Field(default=UNSET, alias="BillingMode")
    """Controls how you are charged for read and write throughput and how you manage capacity. This setting can be
    changed later. PROVISIONED - Sets the read/write capacity mode to PROVISIONED. We recommend using PROVISIONED for
    predictable workloads. PAY_PER_REQUEST - Sets the read/write capacity mode to PAY_PER_REQUEST. We recommend using
    PAY_PER_REQUEST for unpredictable workloads."""


class SourceTableDetailsDict(TypedDict):
    table_name: str
    table_id: str
    table_arn: NotRequired[str]
    table_size_bytes: NotRequired[int]
    key_schema: list[KeySchemaElementDict]
    table_creation_date_time: RFC3339DateTime
    provisioned_throughput: ProvisionedThroughputDict
    on_demand_throughput: NotRequired[OnDemandThroughputDict]
    item_count: NotRequired[int]
    billing_mode: NotRequired[BillingModeOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_settings_description import AutoScalingSettingsDescription, AutoScalingSettingsDescriptionDict
from .enums.index_status_amazon_dynamo_db_global_tables_api import IndexStatusAmazonDynamoDbGlobalTablesApiOrStr


class ReplicaGlobalSecondaryIndexSettingsDescription(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the global secondary index. The name must be unique among all other indexes on this table."""

    index_status: Optional[IndexStatusAmazonDynamoDbGlobalTablesApiOrStr] = Field(default=UNSET, alias="IndexStatus")
    """The current status of the global secondary index: CREATING - The global secondary index is being created.
    UPDATING - The global secondary index is being updated. DELETING - The global secondary index is being deleted.
    ACTIVE - The global secondary index is ready for use."""

    provisioned_read_capacity_units: Optional[int] = Field(default=UNSET, alias="ProvisionedReadCapacityUnits")
    """The maximum number of strongly consistent reads consumed per second before DynamoDB returns a
    ThrottlingException."""

    provisioned_read_capacity_auto_scaling_settings: Optional[AutoScalingSettingsDescription] = Field(
        default=UNSET, alias="ProvisionedReadCapacityAutoScalingSettings"
    )
    provisioned_write_capacity_units: Optional[int] = Field(default=UNSET, alias="ProvisionedWriteCapacityUnits")
    """The maximum number of writes consumed per second before DynamoDB returns a ThrottlingException."""

    provisioned_write_capacity_auto_scaling_settings: Optional[AutoScalingSettingsDescription] = Field(
        default=UNSET, alias="ProvisionedWriteCapacityAutoScalingSettings"
    )


class ReplicaGlobalSecondaryIndexSettingsDescriptionDict(TypedDict):
    index_name: str
    index_status: NotRequired[IndexStatusAmazonDynamoDbGlobalTablesApiOrStr]
    provisioned_read_capacity_units: NotRequired[int]
    provisioned_read_capacity_auto_scaling_settings: NotRequired[AutoScalingSettingsDescriptionDict]
    provisioned_write_capacity_units: NotRequired[int]
    provisioned_write_capacity_auto_scaling_settings: NotRequired[AutoScalingSettingsDescriptionDict]

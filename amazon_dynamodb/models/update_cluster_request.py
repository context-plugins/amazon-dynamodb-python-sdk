from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateClusterRequest(SdkBaseModel):
    cluster_name: str = Field(alias="ClusterName")
    """The name of the DAX cluster to be modified."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the changes being made to the cluster."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """A range of time when maintenance of DAX cluster software will be performed. For example: sun:01:00-sun:09:00.
    Cluster maintenance normally takes less than 30 minutes, and is performed automatically within the maintenance
    window."""

    notification_topic_arn: Optional[str] = Field(default=UNSET, alias="NotificationTopicArn")
    """The Amazon Resource Name (ARN) that identifies the topic."""

    notification_topic_status: Optional[str] = Field(default=UNSET, alias="NotificationTopicStatus")
    """The current state of the topic. A value of “active” means that notifications will be sent to the topic. A value
    of “inactive” means that notifications will not be sent to the topic."""

    parameter_group_name: Optional[str] = Field(default=UNSET, alias="ParameterGroupName")
    """The name of a parameter group for this cluster."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """A list of user-specified security group IDs to be assigned to each node in the DAX cluster. If this parameter is
    not specified, DAX assigns the default VPC security group to each node."""


class UpdateClusterRequestDict(TypedDict):
    cluster_name: str
    description: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    notification_topic_arn: NotRequired[str]
    notification_topic_status: NotRequired[str]
    parameter_group_name: NotRequired[str]
    security_group_ids: NotRequired[list[str]]

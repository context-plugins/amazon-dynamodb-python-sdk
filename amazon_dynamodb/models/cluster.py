from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dax_endpoint import DaxEndpoint, DaxEndpointDict
from .dax_sse_description import DaxSseDescription, DaxSseDescriptionDict
from .enums.cluster_endpoint_encryption_type import ClusterEndpointEncryptionTypeOrStr
from .enums.network_type import NetworkTypeOrStr
from .node import Node, NodeDict
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict
from .parameter_group_status import ParameterGroupStatus, ParameterGroupStatusDict
from .security_group_membership import SecurityGroupMembership, SecurityGroupMembershipDict


class Cluster(SdkBaseModel):
    cluster_name: Optional[str] = Field(default=UNSET, alias="ClusterName")
    """The name of the DAX cluster."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the cluster."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="ClusterArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the cluster."""

    total_nodes: Optional[int] = Field(default=UNSET, alias="TotalNodes")
    """The total number of nodes in the cluster."""

    active_nodes: Optional[int] = Field(default=UNSET, alias="ActiveNodes")
    """The number of nodes in the cluster that are active (i.e., capable of serving requests)."""

    node_type: Optional[str] = Field(default=UNSET, alias="NodeType")
    """The node type for the nodes in the cluster. (All nodes in a DAX cluster are of the same type.)"""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current status of the cluster."""

    cluster_discovery_endpoint: Optional[DaxEndpoint] = Field(default=UNSET, alias="ClusterDiscoveryEndpoint")
    node_ids_to_remove: Optional[list[str]] = Field(default=UNSET, alias="NodeIdsToRemove")
    """A list of nodes to be removed from the cluster."""

    nodes: Optional[list[Node]] = Field(default=UNSET, alias="Nodes")
    """A list of nodes that are currently in the cluster."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """A range of time when maintenance of DAX cluster software will be performed. For example: sun:01:00-sun:09:00.
    Cluster maintenance normally takes less than 30 minutes, and is performed automatically within the maintenance
    window."""

    notification_configuration: Optional[NotificationConfiguration] = Field(
        default=UNSET, alias="NotificationConfiguration"
    )
    subnet_group: Optional[str] = Field(default=UNSET, alias="SubnetGroup")
    """The subnet group where the DAX cluster is running."""

    security_groups: Optional[list[SecurityGroupMembership]] = Field(default=UNSET, alias="SecurityGroups")
    """A list of security groups, and the status of each, for the nodes in the cluster."""

    iam_role_arn: Optional[str] = Field(default=UNSET, alias="IamRoleArn")
    """A valid Amazon Resource Name (ARN) that identifies an IAM role. At runtime, DAX will assume this role and use the
    role's permissions to access DynamoDB on your behalf."""

    parameter_group: Optional[ParameterGroupStatus] = Field(default=UNSET, alias="ParameterGroup")
    sse_description: Optional[DaxSseDescription] = Field(default=UNSET, alias="SSEDescription")
    cluster_endpoint_encryption_type: Optional[ClusterEndpointEncryptionTypeOrStr] = Field(
        default=UNSET, alias="ClusterEndpointEncryptionType"
    )
    """The type of encryption supported by the cluster's endpoint. Values are: NONE for no encryption TLS for Transport
    Layer Security"""

    network_type: Optional[NetworkTypeOrStr] = Field(default=UNSET, alias="NetworkType")
    """The IP address type of the cluster. Values are: ipv4 - IPv4 addresses only ipv6 - IPv6 addresses only dual_stack
    - Both IPv4 and IPv6 addresses"""


class ClusterDict(TypedDict):
    cluster_name: NotRequired[str]
    description: NotRequired[str]
    cluster_arn: NotRequired[str]
    total_nodes: NotRequired[int]
    active_nodes: NotRequired[int]
    node_type: NotRequired[str]
    status: NotRequired[str]
    cluster_discovery_endpoint: NotRequired[DaxEndpointDict]
    node_ids_to_remove: NotRequired[list[str]]
    nodes: NotRequired[list[NodeDict]]
    preferred_maintenance_window: NotRequired[str]
    notification_configuration: NotRequired[NotificationConfigurationDict]
    subnet_group: NotRequired[str]
    security_groups: NotRequired[list[SecurityGroupMembershipDict]]
    iam_role_arn: NotRequired[str]
    parameter_group: NotRequired[ParameterGroupStatusDict]
    sse_description: NotRequired[DaxSseDescriptionDict]
    cluster_endpoint_encryption_type: NotRequired[ClusterEndpointEncryptionTypeOrStr]
    network_type: NotRequired[NetworkTypeOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dax_sse_specification import DaxSseSpecification, DaxSseSpecificationDict
from .dax_tag import DaxTag, DaxTagDict
from .enums.cluster_endpoint_encryption_type_create_cluster_request import (
    ClusterEndpointEncryptionTypeCreateClusterRequestOrStr,
)
from .enums.network_type_create_cluster_request import NetworkTypeCreateClusterRequestOrStr


class CreateClusterRequest(SdkBaseModel):
    cluster_name: str = Field(alias="ClusterName")
    """The cluster identifier. This parameter is stored as a lowercase string. Constraints: A name must contain from 1
    to 20 alphanumeric characters or hyphens. The first character must be a letter. A name cannot end with a hyphen or
    contain two consecutive hyphens."""

    node_type: str = Field(alias="NodeType")
    """The compute and memory capacity of the nodes in the cluster."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the cluster."""

    replication_factor: int = Field(alias="ReplicationFactor")
    """The number of nodes in the DAX cluster. A replication factor of 1 will create a single-node cluster, without any
    read replicas. For additional fault tolerance, you can create a multiple node cluster with one or more read
    replicas. To do this, set ReplicationFactor to a number between 3 (one primary and two read replicas) and 10 (one
    primary and nine read replicas). If the AvailabilityZones parameter is provided, its length must equal the
    ReplicationFactor. Amazon Web Services recommends that you have at least two read replicas per cluster."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zones (AZs) in which the cluster nodes will reside after the cluster has been created or
    updated. If provided, the length of this list must equal the ReplicationFactor parameter. If you omit this
    parameter, DAX will spread the nodes across Availability Zones for the highest availability."""

    subnet_group_name: Optional[str] = Field(default=UNSET, alias="SubnetGroupName")
    """The name of the subnet group to be used for the replication group. DAX clusters can only run in an Amazon VPC
    environment. All of the subnets that you specify in a subnet group must exist in the same VPC."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """A list of security group IDs to be assigned to each node in the DAX cluster. (Each of the security group ID is
    system-generated.) If this parameter is not specified, DAX assigns the default VPC security group to each node."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which maintenance on the DAX cluster is performed. It is specified as a
    range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period.
    Valid values for ddd are: sun mon tue wed thu fri sat Example: sun:05:00-sun:09:00 If you don't specify a preferred
    maintenance window when you create or modify a cache cluster, DAX assigns a 60-minute maintenance window on a
    randomly selected day of the week."""

    notification_topic_arn: Optional[str] = Field(default=UNSET, alias="NotificationTopicArn")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic to which notifications will be sent. The Amazon SNS topic
    owner must be same as the DAX cluster owner."""

    iam_role_arn: str = Field(alias="IamRoleArn")
    """A valid Amazon Resource Name (ARN) that identifies an IAM role. At runtime, DAX will assume this role and use the
    role's permissions to access DynamoDB on your behalf."""

    parameter_group_name: Optional[str] = Field(default=UNSET, alias="ParameterGroupName")
    """The parameter group to be associated with the DAX cluster."""

    tags: Optional[list[DaxTag]] = Field(default=UNSET, alias="Tags")
    """A set of tags to associate with the DAX cluster."""

    sse_specification: Optional[DaxSseSpecification] = Field(default=UNSET, alias="SSESpecification")
    cluster_endpoint_encryption_type: Optional[ClusterEndpointEncryptionTypeCreateClusterRequestOrStr] = Field(
        default=UNSET, alias="ClusterEndpointEncryptionType"
    )
    """The type of encryption the cluster's endpoint should support. Values are: NONE for no encryption TLS for
    Transport Layer Security"""

    network_type: Optional[NetworkTypeCreateClusterRequestOrStr] = Field(default=UNSET, alias="NetworkType")
    """Specifies the IP protocol(s) the cluster uses for network communications. Values are: ipv4 - The cluster is
    accessible only through IPv4 addresses ipv6 - The cluster is accessible only through IPv6 addresses dual_stack - The
    cluster is accessible through both IPv4 and IPv6 addresses. If no explicit NetworkType is provided, the network type
    is derived based on the subnet group's configuration."""


class CreateClusterRequestDict(TypedDict):
    cluster_name: str
    node_type: str
    description: NotRequired[str]
    replication_factor: int
    availability_zones: NotRequired[list[str]]
    subnet_group_name: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    preferred_maintenance_window: NotRequired[str]
    notification_topic_arn: NotRequired[str]
    iam_role_arn: str
    parameter_group_name: NotRequired[str]
    tags: NotRequired[list[DaxTagDict]]
    sse_specification: NotRequired[DaxSseSpecificationDict]
    cluster_endpoint_encryption_type: NotRequired[ClusterEndpointEncryptionTypeCreateClusterRequestOrStr]
    network_type: NotRequired[NetworkTypeCreateClusterRequestOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_definition import AttributeDefinition, AttributeDefinitionDict
from .enums.billing_mode_create_table_input import BillingModeCreateTableInputOrStr
from .enums.global_table_settings_replication_mode_amazon_dynamo_db_tables_api import (
    GlobalTableSettingsReplicationModeAmazonDynamoDbTablesApiOrStr,
)
from .enums.table_class_amazon_dynamo_db_tables_api import TableClassAmazonDynamoDbTablesApiOrStr
from .global_secondary_index import GlobalSecondaryIndex, GlobalSecondaryIndexDict
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .local_secondary_index import LocalSecondaryIndex, LocalSecondaryIndexDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict
from .sse_specification import SseSpecification, SseSpecificationDict
from .stream_specification import StreamSpecification, StreamSpecificationDict
from .tag_model import TagModel, TagModelDict
from .vector_index import VectorIndex, VectorIndexDict
from .warm_throughput import WarmThroughput, WarmThroughputDict


class CreateTableInput(SdkBaseModel):
    attribute_definitions: Optional[list[AttributeDefinition]] = Field(default=UNSET, alias="AttributeDefinitions")
    """An array of attributes that describe the key schema for the table and indexes."""

    table_name: str = Field(alias="TableName")
    """The name of the table to create. You can also provide the Amazon Resource Name (ARN) of the table in this
    parameter."""

    key_schema: Optional[list[KeySchemaElement]] = Field(default=UNSET, alias="KeySchema")
    """Specifies the attributes that make up the primary key for a table or an index. The attributes in KeySchema must
    also be defined in the AttributeDefinitions array. For more information, see Data Model in the Amazon DynamoDB
    Developer Guide. Each KeySchemaElement in the array is composed of: AttributeName - The name of this key attribute.
    KeyType - The role that the key attribute will assume: HASH - partition key RANGE - sort key The partition key of an
    item is also known as its hash attribute. The term "hash attribute" derives from the DynamoDB usage of an internal
    hash function to evenly distr"""

    local_secondary_indexes: Optional[list[LocalSecondaryIndex]] = Field(default=UNSET, alias="LocalSecondaryIndexes")
    """One or more local secondary indexes (the maximum is 5) to be created on the table. Each index is scoped to a
    given partition key value. There is a 10 GB size limit per partition key value; otherwise, the size of a local
    secondary index is unconstrained. Each local secondary index in the array includes the following: IndexName - The
    name of the local secondary index. Must be unique only for this table. KeySchema - Specifies the key schema for the
    local secondary index. The key schema must begin with the same partition key as the table. Projection - Specifies
    attributes that are copied (projecte"""

    global_secondary_indexes: Optional[list[GlobalSecondaryIndex]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexes"
    )
    """One or more global secondary indexes (the maximum is 20) to be created on the table. Each global secondary index
    in the array includes the following: IndexName - The name of the global secondary index. Must be unique only for
    this table. KeySchema - Specifies the key schema for the global secondary index. Each global secondary index
    supports up to 4 partition keys and up to 4 sort keys. Projection - Specifies attributes that are copied (projected)
    from the table into the index. These are in addition to the primary key attributes and index key attributes, which
    are automatically projected. Each"""

    billing_mode: Optional[BillingModeCreateTableInputOrStr] = Field(default=UNSET, alias="BillingMode")
    """Controls how you are charged for read and write throughput and how you manage capacity. This setting can be
    changed later. PAY_PER_REQUEST - We recommend using PAY_PER_REQUEST for most DynamoDB workloads. PAY_PER_REQUEST
    sets the billing mode to On-demand capacity mode. PROVISIONED - We recommend using PROVISIONED for steady workloads
    with predictable growth where capacity requirements can be reliably forecasted. PROVISIONED sets the billing mode to
    Provisioned capacity mode."""

    provisioned_throughput: Optional[ProvisionedThroughput] = Field(default=UNSET, alias="ProvisionedThroughput")
    stream_specification: Optional[StreamSpecification] = Field(default=UNSET, alias="StreamSpecification")
    sse_specification: Optional[SseSpecification] = Field(default=UNSET, alias="SSESpecification")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to label the table. For more information, see Tagging for DynamoDB."""

    table_class: Optional[TableClassAmazonDynamoDbTablesApiOrStr] = Field(default=UNSET, alias="TableClass")
    """The table class of the new table. Valid values are STANDARD and STANDARD_INFREQUENT_ACCESS."""

    deletion_protection_enabled: Optional[bool] = Field(default=UNSET, alias="DeletionProtectionEnabled")
    """Indicates whether deletion protection is to be enabled (true) or disabled (false) on the table."""

    warm_throughput: Optional[WarmThroughput] = Field(default=UNSET, alias="WarmThroughput")
    resource_policy: Optional[str] = Field(default=UNSET, alias="ResourcePolicy")
    """An Amazon Web Services resource-based policy document in JSON format that will be attached to the table. When you
    attach a resource-based policy while creating a table, the policy application is strongly consistent. The maximum
    size supported for a resource-based policy document is 20 KB. DynamoDB counts whitespaces when calculating the size
    of a policy against this limit. For a full list of all considerations that apply for resource-based policies, see
    Resource-based policy considerations. You need to specify the CreateTable and PutResourcePolicy IAM actions for
    authorizing a user to create a"""

    on_demand_throughput: Optional[OnDemandThroughput] = Field(default=UNSET, alias="OnDemandThroughput")
    global_table_source_arn: Optional[str] = Field(default=UNSET, alias="GlobalTableSourceArn")
    """The Amazon Resource Name (ARN) of the source table used for the creation of a multi-account global table."""

    global_table_settings_replication_mode: Optional[
        GlobalTableSettingsReplicationModeAmazonDynamoDbTablesApiOrStr
    ] = Field(default=UNSET, alias="GlobalTableSettingsReplicationMode")
    """Controls the settings synchronization mode for the global table. For multi-account global tables, this parameter
    is required and the only supported value is ENABLED. For same-account global tables, this parameter is set to
    ENABLED_WITH_OVERRIDES."""

    vector_indexes: Optional[list[VectorIndex]] = Field(default=UNSET, alias="VectorIndexes")
    """One or more vector indexes to be created on the table. Each vector index enables similarity search on a vector
    attribute. Each element in the list consists of: IndexName - The name of the vector index. Must be unique within the
    table. VectorAttribute - The attribute that contains vector embeddings. If multiple vector indexes reference the
    same attribute, they must all use the same number of dimensions. Dimensions - The number of dimensions in each
    vector. DistanceFunction - The distance function used to calculate similarity. Valid values: COSINE, EUCLIDEAN,
    DOT_PRODUCT. Projection - Specifies"""


class CreateTableInputDict(TypedDict):
    attribute_definitions: NotRequired[list[AttributeDefinitionDict]]
    table_name: str
    key_schema: NotRequired[list[KeySchemaElementDict]]
    local_secondary_indexes: NotRequired[list[LocalSecondaryIndexDict]]
    global_secondary_indexes: NotRequired[list[GlobalSecondaryIndexDict]]
    billing_mode: NotRequired[BillingModeCreateTableInputOrStr]
    provisioned_throughput: NotRequired[ProvisionedThroughputDict]
    stream_specification: NotRequired[StreamSpecificationDict]
    sse_specification: NotRequired[SseSpecificationDict]
    tags: NotRequired[list[TagModelDict]]
    table_class: NotRequired[TableClassAmazonDynamoDbTablesApiOrStr]
    deletion_protection_enabled: NotRequired[bool]
    warm_throughput: NotRequired[WarmThroughputDict]
    resource_policy: NotRequired[str]
    on_demand_throughput: NotRequired[OnDemandThroughputDict]
    global_table_source_arn: NotRequired[str]
    global_table_settings_replication_mode: NotRequired[GlobalTableSettingsReplicationModeAmazonDynamoDbTablesApiOrStr]
    vector_indexes: NotRequired[list[VectorIndexDict]]

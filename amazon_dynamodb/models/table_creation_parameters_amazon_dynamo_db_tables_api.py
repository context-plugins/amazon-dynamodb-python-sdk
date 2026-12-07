from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_definition import AttributeDefinition, AttributeDefinitionDict
from .enums.billing_mode_table_creation_parameters import BillingModeTableCreationParametersOrStr
from .global_secondary_index import GlobalSecondaryIndex, GlobalSecondaryIndexDict
from .key_schema_element import KeySchemaElement, KeySchemaElementDict
from .on_demand_throughput import OnDemandThroughput, OnDemandThroughputDict
from .provisioned_throughput import ProvisionedThroughput, ProvisionedThroughputDict
from .sse_specification import SseSpecification, SseSpecificationDict
from .vector_index import VectorIndex, VectorIndexDict


class TableCreationParametersAmazonDynamoDbTablesApi(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table created as part of the import operation."""

    attribute_definitions: list[AttributeDefinition] = Field(alias="AttributeDefinitions")
    """The attributes of the table created as part of the import operation."""

    key_schema: list[KeySchemaElement] = Field(alias="KeySchema")
    """The primary key and option sort key of the table created as part of the import operation."""

    billing_mode: Optional[BillingModeTableCreationParametersOrStr] = Field(default=UNSET, alias="BillingMode")
    """The billing mode for provisioning the table created as part of the import operation."""

    provisioned_throughput: Optional[ProvisionedThroughput] = Field(default=UNSET, alias="ProvisionedThroughput")
    on_demand_throughput: Optional[OnDemandThroughput] = Field(default=UNSET, alias="OnDemandThroughput")
    sse_specification: Optional[SseSpecification] = Field(default=UNSET, alias="SSESpecification")
    global_secondary_indexes: Optional[list[GlobalSecondaryIndex]] = Field(
        default=UNSET, alias="GlobalSecondaryIndexes"
    )
    """The Global Secondary Indexes (GSI) of the table to be created as part of the import operation."""

    vector_indexes: Optional[list[VectorIndex]] = Field(default=UNSET, alias="VectorIndexes")
    """The vector indexes of the table to be created as part of the import operation."""


class TableCreationParametersAmazonDynamoDbTablesApiDict(TypedDict):
    table_name: str
    attribute_definitions: list[AttributeDefinitionDict]
    key_schema: list[KeySchemaElementDict]
    billing_mode: NotRequired[BillingModeTableCreationParametersOrStr]
    provisioned_throughput: NotRequired[ProvisionedThroughputDict]
    on_demand_throughput: NotRequired[OnDemandThroughputDict]
    sse_specification: NotRequired[SseSpecificationDict]
    global_secondary_indexes: NotRequired[list[GlobalSecondaryIndexDict]]
    vector_indexes: NotRequired[list[VectorIndexDict]]

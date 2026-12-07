from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.distance_function_vector_index_description import DistanceFunctionVectorIndexDescriptionOrStr
from .enums.index_status_vector_index_description import IndexStatusVectorIndexDescriptionOrStr
from .projection import Projection, ProjectionDict
from .search_schema_element import SearchSchemaElement, SearchSchemaElementDict
from .vector_attribute_definition import VectorAttributeDefinition, VectorAttributeDefinitionDict


class VectorIndexDescriptionAmazonDynamoDbTablesApi(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of the vector index."""

    search_schema: Optional[list[SearchSchemaElement]] = Field(default=UNSET, alias="SearchSchema")
    """The search schema that defines partition key and inline filter attributes for the vector index."""

    projection: Optional[Projection] = Field(default=UNSET, alias="Projection")
    vector_attribute: Optional[VectorAttributeDefinition] = Field(default=UNSET, alias="VectorAttribute")
    dimensions: Optional[int] = Field(default=UNSET, alias="Dimensions")
    """The number of dimensions in each vector."""

    distance_function: Optional[DistanceFunctionVectorIndexDescriptionOrStr] = Field(
        default=UNSET, alias="DistanceFunction"
    )
    """The distance function used to calculate similarity between vectors."""

    index_status: Optional[IndexStatusVectorIndexDescriptionOrStr] = Field(default=UNSET, alias="IndexStatus")
    """The current state of the vector index: CREATING - The index is being created. ACTIVE - The index is ready for
    use. DELETING - The index is being deleted."""

    backfilling: Optional[bool] = Field(default=UNSET, alias="Backfilling")
    """Specifies whether the index is currently backfilling. During backfill, SearchVectors operations might return
    incomplete results."""

    index_size_bytes: Optional[int] = Field(default=UNSET, alias="IndexSizeBytes")
    """The total size of the vector index, in bytes. Amazon DynamoDB updates this value approximately every six hours.
    Recent changes might not be reflected in this value."""

    item_count: Optional[int] = Field(default=UNSET, alias="ItemCount")
    """The number of items indexed in the vector index. Amazon DynamoDB updates this value approximately every six
    hours. Recent changes might not be reflected in this value."""

    index_arn: Optional[str] = Field(default=UNSET, alias="IndexArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the vector index."""


class VectorIndexDescriptionAmazonDynamoDbTablesApiDict(TypedDict):
    index_name: NotRequired[str]
    search_schema: NotRequired[list[SearchSchemaElementDict]]
    projection: NotRequired[ProjectionDict]
    vector_attribute: NotRequired[VectorAttributeDefinitionDict]
    dimensions: NotRequired[int]
    distance_function: NotRequired[DistanceFunctionVectorIndexDescriptionOrStr]
    index_status: NotRequired[IndexStatusVectorIndexDescriptionOrStr]
    backfilling: NotRequired[bool]
    index_size_bytes: NotRequired[int]
    item_count: NotRequired[int]
    index_arn: NotRequired[str]

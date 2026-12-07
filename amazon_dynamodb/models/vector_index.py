from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.distance_function_vector_index import DistanceFunctionVectorIndexOrStr
from .projection import Projection, ProjectionDict
from .search_schema_element import SearchSchemaElement, SearchSchemaElementDict
from .vector_attribute_definition import VectorAttributeDefinition, VectorAttributeDefinitionDict


class VectorIndex(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the vector index."""

    vector_attribute: VectorAttributeDefinition = Field(alias="VectorAttribute")
    search_schema: Optional[list[SearchSchemaElement]] = Field(default=UNSET, alias="SearchSchema")
    """The search schema that defines partition key and inline filter attributes for the vector index."""

    projection: Projection = Field(alias="Projection")
    dimensions: int = Field(alias="Dimensions")
    """The number of dimensions in each vector."""

    distance_function: DistanceFunctionVectorIndexOrStr = Field(alias="DistanceFunction")
    """The distance function used to calculate similarity between vectors. Valid values: COSINE, EUCLIDEAN,
    DOT_PRODUCT."""


class VectorIndexDict(TypedDict):
    index_name: str
    vector_attribute: VectorAttributeDefinitionDict
    search_schema: NotRequired[list[SearchSchemaElementDict]]
    projection: ProjectionDict
    dimensions: int
    distance_function: DistanceFunctionVectorIndexOrStr

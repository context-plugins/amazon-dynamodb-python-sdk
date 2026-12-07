from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.distance_function_create_vector_index_action import DistanceFunctionCreateVectorIndexActionOrStr
from .projection import Projection, ProjectionDict
from .search_schema_element import SearchSchemaElement, SearchSchemaElementDict
from .vector_attribute_definition import VectorAttributeDefinition, VectorAttributeDefinitionDict


class CreateVectorIndexAction(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the vector index. Must be unique within the table."""

    vector_attribute: VectorAttributeDefinition = Field(alias="VectorAttribute")
    search_schema: Optional[list[SearchSchemaElement]] = Field(default=UNSET, alias="SearchSchema")
    """The partition key and inline filter attribute definitions for the vector index."""

    projection: Projection = Field(alias="Projection")
    dimensions: int = Field(alias="Dimensions")
    """The number of dimensions in each vector."""

    distance_function: DistanceFunctionCreateVectorIndexActionOrStr = Field(alias="DistanceFunction")
    """The distance function used to calculate similarity. Valid values: COSINE, EUCLIDEAN, DOT_PRODUCT."""


class CreateVectorIndexActionDict(TypedDict):
    index_name: str
    vector_attribute: VectorAttributeDefinitionDict
    search_schema: NotRequired[list[SearchSchemaElementDict]]
    projection: ProjectionDict
    dimensions: int
    distance_function: DistanceFunctionCreateVectorIndexActionOrStr

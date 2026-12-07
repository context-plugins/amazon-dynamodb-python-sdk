from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.distance_function import DistanceFunctionOrStr
from .projection import Projection, ProjectionDict
from .search_schema_element import SearchSchemaElement, SearchSchemaElementDict
from .vector_attribute_definition import VectorAttributeDefinition, VectorAttributeDefinitionDict


class VectorIndexInfo(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of the vector index."""

    vector_attribute: Optional[VectorAttributeDefinition] = Field(default=UNSET, alias="VectorAttribute")
    search_schema: Optional[list[SearchSchemaElement]] = Field(default=UNSET, alias="SearchSchema")
    """The search schema that defines partition key and inline filter attributes for the vector index."""

    projection: Optional[Projection] = Field(default=UNSET, alias="Projection")
    dimensions: Optional[int] = Field(default=UNSET, alias="Dimensions")
    """The number of dimensions in each vector."""

    distance_function: Optional[DistanceFunctionOrStr] = Field(default=UNSET, alias="DistanceFunction")
    """The distance function used to calculate similarity between vectors."""


class VectorIndexInfoDict(TypedDict):
    index_name: NotRequired[str]
    vector_attribute: NotRequired[VectorAttributeDefinitionDict]
    search_schema: NotRequired[list[SearchSchemaElementDict]]
    projection: NotRequired[ProjectionDict]
    dimensions: NotRequired[int]
    distance_function: NotRequired[DistanceFunctionOrStr]

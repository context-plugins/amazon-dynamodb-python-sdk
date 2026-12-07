from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.search_schema_element_type import SearchSchemaElementTypeOrStr


class SearchSchemaElement(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """The name of the attribute."""

    search_schema_element_type: SearchSchemaElementTypeOrStr = Field(alias="SearchSchemaElementType")
    """The role of the attribute in the search schema. Valid values: HASH - A partition key that partitions the vector
    index for independent scaling. When specified, you must provide this attribute's value in the
    SearchConditionExpression. INLINE_FILTER - An attribute projected into the vector index for filtering at the storage
    layer during search. Inline filters are optional in the SearchConditionExpression."""


class SearchSchemaElementDict(TypedDict):
    attribute_name: str
    search_schema_element_type: SearchSchemaElementTypeOrStr

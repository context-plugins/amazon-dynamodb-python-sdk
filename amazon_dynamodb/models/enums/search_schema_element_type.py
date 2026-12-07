from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SearchSchemaElementType(str, Enum):
    """The role of the attribute in the search schema. Valid values: HASH - A partition key that partitions the vector
    index for independent scaling. When specified, you must provide this attribute's value in the
    SearchConditionExpression. INLINE_FILTER - An attribute projected into the vector index for filtering at the storage
    layer during search. Inline filters are optional in the SearchConditionExpression."""

    HASH = "HASH"
    INLINE_FILTER = "INLINE_FILTER"

    __str__ = str.__str__


SearchSchemaElementTypeOrStr: TypeAlias = Annotated[
    SearchSchemaElementType | str, open_enum_validator(SearchSchemaElementType)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DistanceFunctionVectorIndex(str, Enum):
    """The distance function used to calculate similarity between vectors. Valid values: COSINE, EUCLIDEAN,
    DOT_PRODUCT."""

    COSINE = "COSINE"
    DOT_PRODUCT = "DOT_PRODUCT"
    EUCLIDEAN = "EUCLIDEAN"

    __str__ = str.__str__


DistanceFunctionVectorIndexOrStr: TypeAlias = Annotated[
    DistanceFunctionVectorIndex | str, open_enum_validator(DistanceFunctionVectorIndex)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DistanceFunctionVectorIndexDescription(str, Enum):
    """The distance function used to calculate similarity between vectors."""

    COSINE = "COSINE"
    DOT_PRODUCT = "DOT_PRODUCT"
    EUCLIDEAN = "EUCLIDEAN"

    __str__ = str.__str__


DistanceFunctionVectorIndexDescriptionOrStr: TypeAlias = Annotated[
    DistanceFunctionVectorIndexDescription | str, open_enum_validator(DistanceFunctionVectorIndexDescription)
]

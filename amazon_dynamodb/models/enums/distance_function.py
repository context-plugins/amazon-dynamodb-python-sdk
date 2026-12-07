from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DistanceFunction(str, Enum):
    """The distance function used to calculate similarity between vectors."""

    COSINE = "COSINE"
    DOT_PRODUCT = "DOT_PRODUCT"
    EUCLIDEAN = "EUCLIDEAN"

    __str__ = str.__str__


DistanceFunctionOrStr: TypeAlias = Annotated[DistanceFunction | str, open_enum_validator(DistanceFunction)]

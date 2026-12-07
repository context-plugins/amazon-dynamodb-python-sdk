from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DistanceFunctionCreateVectorIndexAction(str, Enum):
    """The distance function used to calculate similarity. Valid values: COSINE, EUCLIDEAN, DOT_PRODUCT."""

    COSINE = "COSINE"
    DOT_PRODUCT = "DOT_PRODUCT"
    EUCLIDEAN = "EUCLIDEAN"

    __str__ = str.__str__


DistanceFunctionCreateVectorIndexActionOrStr: TypeAlias = Annotated[
    DistanceFunctionCreateVectorIndexAction | str, open_enum_validator(DistanceFunctionCreateVectorIndexAction)
]

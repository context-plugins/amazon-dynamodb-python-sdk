from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSearchVectors(str, Enum):
    DYNAMO_DB_20120810_SEARCH_VECTORS = "DynamoDB_20120810.SearchVectors"

    __str__ = str.__str__


XAmzTargetSearchVectorsOrStr: TypeAlias = Annotated[
    XAmzTargetSearchVectors | str, open_enum_validator(XAmzTargetSearchVectors)
]

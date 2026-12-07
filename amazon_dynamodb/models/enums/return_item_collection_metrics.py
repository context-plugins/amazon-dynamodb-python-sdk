from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnItemCollectionMetrics(str, Enum):
    """Determines whether item collection metrics are returned. If set to SIZE, the response includes statistics about
    item collections, if any, that were modified during the operation are returned in the response. If set to NONE (the
    default), no statistics are returned."""

    SIZE = "SIZE"
    NONE = "NONE"

    __str__ = str.__str__


ReturnItemCollectionMetricsOrStr: TypeAlias = Annotated[
    ReturnItemCollectionMetrics | str, open_enum_validator(ReturnItemCollectionMetrics)
]

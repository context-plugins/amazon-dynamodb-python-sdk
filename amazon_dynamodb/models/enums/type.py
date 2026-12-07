from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """Contains the type of filter to be applied on the DescribeStream API. Currently, the only value this parameter
    accepts is CHILD_SHARDS."""

    CHILD_SHARDS = "CHILD_SHARDS"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]

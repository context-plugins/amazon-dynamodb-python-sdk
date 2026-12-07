from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteParameterGroup(str, Enum):
    AMAZON_DAXV3_DELETE_PARAMETER_GROUP = "AmazonDAXV3.DeleteParameterGroup"

    __str__ = str.__str__


XAmzTargetDeleteParameterGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteParameterGroup | str, open_enum_validator(XAmzTargetDeleteParameterGroup)
]

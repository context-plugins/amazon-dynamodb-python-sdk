from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateParameterGroup(str, Enum):
    AMAZON_DAXV3_UPDATE_PARAMETER_GROUP = "AmazonDAXV3.UpdateParameterGroup"

    __str__ = str.__str__


XAmzTargetUpdateParameterGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateParameterGroup | str, open_enum_validator(XAmzTargetUpdateParameterGroup)
]

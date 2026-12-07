from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDefaultParameters(str, Enum):
    AMAZON_DAXV3_DESCRIBE_DEFAULT_PARAMETERS = "AmazonDAXV3.DescribeDefaultParameters"

    __str__ = str.__str__


XAmzTargetDescribeDefaultParametersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDefaultParameters | str, open_enum_validator(XAmzTargetDescribeDefaultParameters)
]

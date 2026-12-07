from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeParameters(str, Enum):
    AMAZON_DAXV3_DESCRIBE_PARAMETERS = "AmazonDAXV3.DescribeParameters"

    __str__ = str.__str__


XAmzTargetDescribeParametersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeParameters | str, open_enum_validator(XAmzTargetDescribeParameters)
]

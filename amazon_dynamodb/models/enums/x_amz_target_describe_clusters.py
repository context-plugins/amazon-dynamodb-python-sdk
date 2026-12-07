from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeClusters(str, Enum):
    AMAZON_DAXV3_DESCRIBE_CLUSTERS = "AmazonDAXV3.DescribeClusters"

    __str__ = str.__str__


XAmzTargetDescribeClustersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeClusters | str, open_enum_validator(XAmzTargetDescribeClusters)
]

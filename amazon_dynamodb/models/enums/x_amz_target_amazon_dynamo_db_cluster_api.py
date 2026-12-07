from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbClusterApi(str, Enum):
    AMAZON_DAXV3_CREATE_CLUSTER = "AmazonDAXV3.CreateCluster"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbClusterApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbClusterApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbClusterApi)
]

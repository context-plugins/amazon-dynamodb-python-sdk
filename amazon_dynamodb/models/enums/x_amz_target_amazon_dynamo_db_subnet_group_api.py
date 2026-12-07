from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbSubnetGroupApi(str, Enum):
    AMAZON_DAXV3_CREATE_SUBNET_GROUP = "AmazonDAXV3.CreateSubnetGroup"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbSubnetGroupApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbSubnetGroupApi)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbParameterGroupApi(str, Enum):
    AMAZON_DAXV3_CREATE_PARAMETER_GROUP = "AmazonDAXV3.CreateParameterGroup"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbParameterGroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbParameterGroupApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbParameterGroupApi)
]

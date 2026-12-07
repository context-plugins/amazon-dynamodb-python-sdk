from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbResourcePoliciesApi(str, Enum):
    DYNAMO_DB_20120810_DELETE_RESOURCE_POLICY = "DynamoDB_20120810.DeleteResourcePolicy"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbResourcePoliciesApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbResourcePoliciesApi)
]

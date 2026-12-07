from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetResourcePolicy(str, Enum):
    DYNAMO_DB_20120810_GET_RESOURCE_POLICY = "DynamoDB_20120810.GetResourcePolicy"

    __str__ = str.__str__


XAmzTargetGetResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetResourcePolicy | str, open_enum_validator(XAmzTargetGetResourcePolicy)
]

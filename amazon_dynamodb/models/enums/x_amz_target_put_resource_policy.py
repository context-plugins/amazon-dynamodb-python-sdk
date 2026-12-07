from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutResourcePolicy(str, Enum):
    DYNAMO_DB_20120810_PUT_RESOURCE_POLICY = "DynamoDB_20120810.PutResourcePolicy"

    __str__ = str.__str__


XAmzTargetPutResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutResourcePolicy | str, open_enum_validator(XAmzTargetPutResourcePolicy)
]

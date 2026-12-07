from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetQuery(str, Enum):
    DYNAMO_DB_20120810_QUERY = "DynamoDB_20120810.Query"

    __str__ = str.__str__


XAmzTargetQueryOrStr: TypeAlias = Annotated[XAmzTargetQuery | str, open_enum_validator(XAmzTargetQuery)]

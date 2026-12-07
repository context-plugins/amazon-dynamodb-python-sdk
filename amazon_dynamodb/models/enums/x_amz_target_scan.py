from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetScan(str, Enum):
    DYNAMO_DB_20120810_SCAN = "DynamoDB_20120810.Scan"

    __str__ = str.__str__


XAmzTargetScanOrStr: TypeAlias = Annotated[XAmzTargetScan | str, open_enum_validator(XAmzTargetScan)]

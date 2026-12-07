from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRecords(str, Enum):
    DYNAMO_DB_STREAMS_20120810_GET_RECORDS = "DynamoDBStreams_20120810.GetRecords"

    __str__ = str.__str__


XAmzTargetGetRecordsOrStr: TypeAlias = Annotated[XAmzTargetGetRecords | str, open_enum_validator(XAmzTargetGetRecords)]

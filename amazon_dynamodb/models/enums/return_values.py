from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnValues(str, Enum):
    """Use ReturnValues if you want to get the item attributes as they appeared before they were deleted. For
    DeleteItem, the valid values are: NONE - If ReturnValues is not specified, or if its value is NONE, then nothing is
    returned. (This setting is the default for ReturnValues.) ALL_OLD - The content of the old item is returned. There
    is no additional cost associated with requesting a return value aside from the small network and processing overhead
    of receiving a larger response. No read capacity units are consumed. The ReturnValues parameter is used by several
    DynamoDB operations; however, Dele"""

    NONE = "NONE"
    ALL_OLD = "ALL_OLD"
    UPDATED_OLD = "UPDATED_OLD"
    ALL_NEW = "ALL_NEW"
    UPDATED_NEW = "UPDATED_NEW"

    __str__ = str.__str__


ReturnValuesOrStr: TypeAlias = Annotated[ReturnValues | str, open_enum_validator(ReturnValues)]

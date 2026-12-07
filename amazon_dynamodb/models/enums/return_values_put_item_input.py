from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnValuesPutItemInput(str, Enum):
    """Use ReturnValues if you want to get the item attributes as they appeared before they were updated with the
    PutItem request. For PutItem, the valid values are: NONE - If ReturnValues is not specified, or if its value is
    NONE, then nothing is returned. (This setting is the default for ReturnValues.) ALL_OLD - If PutItem overwrote an
    attribute name-value pair, then the content of the old item is returned. The values returned are strongly
    consistent. There is no additional cost associated with requesting a return value aside from the small network and
    processing overhead of receiving a larger resp"""

    NONE = "NONE"
    ALL_OLD = "ALL_OLD"
    UPDATED_OLD = "UPDATED_OLD"
    ALL_NEW = "ALL_NEW"
    UPDATED_NEW = "UPDATED_NEW"

    __str__ = str.__str__


ReturnValuesPutItemInputOrStr: TypeAlias = Annotated[
    ReturnValuesPutItemInput | str, open_enum_validator(ReturnValuesPutItemInput)
]

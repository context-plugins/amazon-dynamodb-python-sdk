from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventName(str, Enum):
    """The type of data modification that was performed on the DynamoDB table: INSERT - a new item was added to the
    table. MODIFY - one or more of an existing item's attributes were modified. REMOVE - the item was deleted from the
    table"""

    INSERT = "INSERT"
    MODIFY = "MODIFY"
    REMOVE = "REMOVE"

    __str__ = str.__str__


EventNameOrStr: TypeAlias = Annotated[EventName | str, open_enum_validator(EventName)]

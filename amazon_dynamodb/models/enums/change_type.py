from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChangeType(str, Enum):
    """The conditions under which changes to this parameter can be applied. For example, requires-reboot indicates that
    a new value for this parameter will only take effect if a node is rebooted."""

    IMMEDIATE = "IMMEDIATE"
    REQUIRES_REBOOT = "REQUIRES_REBOOT"

    __str__ = str.__str__


ChangeTypeOrStr: TypeAlias = Annotated[ChangeType | str, open_enum_validator(ChangeType)]

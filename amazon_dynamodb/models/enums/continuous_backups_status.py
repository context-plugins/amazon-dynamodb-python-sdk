from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContinuousBackupsStatus(str, Enum):
    """ContinuousBackupsStatus can be one of the following states: ENABLED, DISABLED"""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ContinuousBackupsStatusOrStr: TypeAlias = Annotated[
    ContinuousBackupsStatus | str, open_enum_validator(ContinuousBackupsStatus)
]

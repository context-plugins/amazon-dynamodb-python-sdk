from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GlobalTableSettingsReplicationModeTableDescription(str, Enum):
    """Indicates one of the settings synchronization modes for the global table: ENABLED: Indicates that the settings
    synchronization mode for the global table is enabled. DISABLED: Indicates that the settings synchronization mode for
    the global table is disabled. ENABLED_WITH_OVERRIDES: This mode is set by default for a same account global table.
    Indicates that certain global table settings can be overridden."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ENABLED_WITH_OVERRIDES = "ENABLED_WITH_OVERRIDES"

    __str__ = str.__str__


GlobalTableSettingsReplicationModeTableDescriptionOrStr: TypeAlias = Annotated[
    GlobalTableSettingsReplicationModeTableDescription | str,
    open_enum_validator(GlobalTableSettingsReplicationModeTableDescription),
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GlobalTableSettingsReplicationModeUpdateTableInput(str, Enum):
    """Controls the settings replication mode for a global table replica. This attribute can be defined using
    UpdateTable operation only on a regional table with values: ENABLED: Defines settings replication on a regional
    table to be used as a source table for creating Multi-Account Global Table. DISABLED: Remove settings replication on
    a regional table. Settings replication needs to be defined to ENABLED again in order to create a Multi-Account
    Global Table using this table."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ENABLED_WITH_OVERRIDES = "ENABLED_WITH_OVERRIDES"

    __str__ = str.__str__


GlobalTableSettingsReplicationModeUpdateTableInputOrStr: TypeAlias = Annotated[
    GlobalTableSettingsReplicationModeUpdateTableInput | str,
    open_enum_validator(GlobalTableSettingsReplicationModeUpdateTableInput),
]

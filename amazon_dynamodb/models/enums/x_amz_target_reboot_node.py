from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRebootNode(str, Enum):
    AMAZON_DAXV3_REBOOT_NODE = "AmazonDAXV3.RebootNode"

    __str__ = str.__str__


XAmzTargetRebootNodeOrStr: TypeAlias = Annotated[XAmzTargetRebootNode | str, open_enum_validator(XAmzTargetRebootNode)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClusterEndpointEncryptionType(str, Enum):
    """The type of encryption supported by the cluster's endpoint. Values are: NONE for no encryption TLS for Transport
    Layer Security"""

    NONE = "NONE"
    TLS = "TLS"

    __str__ = str.__str__


ClusterEndpointEncryptionTypeOrStr: TypeAlias = Annotated[
    ClusterEndpointEncryptionType | str, open_enum_validator(ClusterEndpointEncryptionType)
]

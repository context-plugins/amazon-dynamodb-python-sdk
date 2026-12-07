from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClusterEndpointEncryptionTypeCreateClusterRequest(str, Enum):
    """The type of encryption the cluster's endpoint should support. Values are: NONE for no encryption TLS for
    Transport Layer Security"""

    NONE = "NONE"
    TLS = "TLS"

    __str__ = str.__str__


ClusterEndpointEncryptionTypeCreateClusterRequestOrStr: TypeAlias = Annotated[
    ClusterEndpointEncryptionTypeCreateClusterRequest | str,
    open_enum_validator(ClusterEndpointEncryptionTypeCreateClusterRequest),
]

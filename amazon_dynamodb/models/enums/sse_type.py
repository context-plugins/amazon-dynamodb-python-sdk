from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SseType(str, Enum):
    """Server-side encryption type. The only supported value is: KMS - Server-side encryption that uses Key Management
    Service. The key is stored in your account and is managed by KMS (KMS charges apply)."""

    AES256 = "AES256"
    KMS = "KMS"

    __str__ = str.__str__


SseTypeOrStr: TypeAlias = Annotated[SseType | str, open_enum_validator(SseType)]

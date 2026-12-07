from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3SseAlgorithm(str, Enum):
    """The server-side encryption algorithm for the output objects. Valid values are AES256 and KMS. If you don't
    specify a value, Amazon S3 applies the destination bucket's default encryption settings."""

    AES256 = "AES256"
    KMS = "KMS"

    __str__ = str.__str__


S3SseAlgorithmOrStr: TypeAlias = Annotated[S3SseAlgorithm | str, open_enum_validator(S3SseAlgorithm)]

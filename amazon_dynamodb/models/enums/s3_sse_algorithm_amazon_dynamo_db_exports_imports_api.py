from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3SseAlgorithmAmazonDynamoDbExportsImportsApi(str, Enum):
    """Type of encryption used on the bucket where export data is stored. Valid values for S3SseAlgorithm are: AES256 -
    server-side encryption with Amazon S3 managed keys KMS - server-side encryption with KMS managed keys"""

    AES256 = "AES256"
    KMS = "KMS"

    __str__ = str.__str__


S3SseAlgorithmAmazonDynamoDbExportsImportsApiOrStr: TypeAlias = Annotated[
    S3SseAlgorithmAmazonDynamoDbExportsImportsApi | str,
    open_enum_validator(S3SseAlgorithmAmazonDynamoDbExportsImportsApi),
]

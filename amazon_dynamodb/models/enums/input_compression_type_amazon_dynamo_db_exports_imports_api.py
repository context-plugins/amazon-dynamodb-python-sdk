from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputCompressionTypeAmazonDynamoDbExportsImportsApi(str, Enum):
    """The compression options for the data that has been imported into the target table. The values are NONE, GZIP, or
    ZSTD."""

    GZIP = "GZIP"
    ZSTD = "ZSTD"
    NONE = "NONE"

    __str__ = str.__str__


InputCompressionTypeAmazonDynamoDbExportsImportsApiOrStr: TypeAlias = Annotated[
    InputCompressionTypeAmazonDynamoDbExportsImportsApi | str,
    open_enum_validator(InputCompressionTypeAmazonDynamoDbExportsImportsApi),
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputFormatAmazonDynamoDbExportsImportsApi(str, Enum):
    """The format of the source data going into the target table."""

    DYNAMODB_JSON = "DYNAMODB_JSON"
    ION = "ION"
    CSV = "CSV"

    __str__ = str.__str__


InputFormatAmazonDynamoDbExportsImportsApiOrStr: TypeAlias = Annotated[
    InputFormatAmazonDynamoDbExportsImportsApi | str, open_enum_validator(InputFormatAmazonDynamoDbExportsImportsApi)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonDynamoDbTagsApi(str, Enum):
    AMAZON_DAXV3_LIST_TAGS = "AmazonDAXV3.ListTags"

    __str__ = str.__str__


XAmzTargetAmazonDynamoDbTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonDynamoDbTagsApi | str, open_enum_validator(XAmzTargetAmazonDynamoDbTagsApi)
]

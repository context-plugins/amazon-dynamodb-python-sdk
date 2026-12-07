from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportViewType(str, Enum):
    """The view type that was chosen for the export. Valid values are NEW_AND_OLD_IMAGES and NEW_IMAGES. The default
    value is NEW_AND_OLD_IMAGES. NEW_AND_OLD_IMAGES exports both the new and old images of each changed item, while
    NEW_IMAGES exports only the new (latest) image. The view type you choose determines the structure of each item in
    the output for insert, update, and delete operations. For details and examples of how each view type shapes the
    export output, see DynamoDB table export output format in the Amazon DynamoDB Developer Guide."""

    NEW_IMAGE = "NEW_IMAGE"
    NEW_AND_OLD_IMAGES = "NEW_AND_OLD_IMAGES"

    __str__ = str.__str__


ExportViewTypeOrStr: TypeAlias = Annotated[ExportViewType | str, open_enum_validator(ExportViewType)]

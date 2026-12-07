from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConditionalOperator(str, Enum):
    """This is a legacy parameter. Use FilterExpression instead. For more information, see ConditionalOperator in the
    Amazon DynamoDB Developer Guide."""

    AND = "AND"
    OR = "OR"

    __str__ = str.__str__


ConditionalOperatorOrStr: TypeAlias = Annotated[ConditionalOperator | str, open_enum_validator(ConditionalOperator)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConditionalOperatorAmazonDynamoDbItemsApi(str, Enum):
    """This is a legacy parameter. Use ConditionExpression instead. For more information, see ConditionalOperator in the
    Amazon DynamoDB Developer Guide."""

    AND = "AND"
    OR = "OR"

    __str__ = str.__str__


ConditionalOperatorAmazonDynamoDbItemsApiOrStr: TypeAlias = Annotated[
    ConditionalOperatorAmazonDynamoDbItemsApi | str, open_enum_validator(ConditionalOperatorAmazonDynamoDbItemsApi)
]

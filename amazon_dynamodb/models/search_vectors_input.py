from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.return_consumed_capacity import ReturnConsumedCapacityOrStr


class SearchVectorsInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name or Amazon Resource Name (ARN) of the table containing the vector index."""

    index_name: str = Field(alias="IndexName")
    """The name of the vector index to search. The index must be in the ACTIVE state."""

    return_consumed_capacity: Optional[ReturnConsumedCapacityOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in an expression. Use the # character in an expression to
    dereference an attribute name."""

    expression_attribute_values: Optional[dict[str, AttributeValue]] = Field(
        default=UNSET, alias="ExpressionAttributeValues"
    )
    """One or more values that can be substituted in an expression. Use the : character in an expression to dereference
    an attribute value."""

    projection_expression: Optional[str] = Field(default=UNSET, alias="ProjectionExpression")
    """A string that identifies one or more attributes to retrieve from the index. Separate attribute names with commas.
    If not specified, the operation returns all attributes projected into the vector index. Only attributes projected
    into the vector index can be retrieved."""

    search_vector: list[AttributeValue] = Field(alias="SearchVector")
    """The search vector to compare against the indexed vectors. Each element is a 32-bit IEEE-754 floating point
    number, provided in DynamoDB list format. The number of dimensions must match the number of dimensions configured
    for the vector index."""

    search_condition_expression: Optional[str] = Field(default=UNSET, alias="SearchConditionExpression")
    """A condition expression used to filter the vector search results. The expression can reference attributes defined
    in the vector index search schema, including HASH and INLINE_FILTER key elements. The HASH and INLINE_FILTER
    attributes support only the equality operator (=). You can reference only top-level attributes from the search
    schema."""

    top_k: int = Field(alias="TopK")
    """The number of most similar results to return."""


class SearchVectorsInputDict(TypedDict):
    table_name: str
    index_name: str
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityOrStr]
    expression_attribute_names: NotRequired[dict[str, str]]
    expression_attribute_values: NotRequired[dict[str, AttributeValueDict]]
    projection_expression: NotRequired[str]
    search_vector: list[AttributeValueDict]
    search_condition_expression: NotRequired[str]
    top_k: int

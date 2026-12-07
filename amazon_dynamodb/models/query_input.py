from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .condition import Condition, ConditionDict
from .enums.conditional_operator import ConditionalOperatorOrStr
from .enums.return_consumed_capacity import ReturnConsumedCapacityOrStr
from .enums.select import SelectOrStr


class QueryInput(SdkBaseModel):
    table_name: str = Field(alias="TableName")
    """The name of the table containing the requested items. You can also provide the Amazon Resource Name (ARN) of the
    table in this parameter."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The name of an index to query. This index can be any local secondary index or global secondary index on the
    table. Note that if you use the IndexName parameter, you must also provide TableName."""

    select: Optional[SelectOrStr] = Field(default=UNSET, alias="Select")
    """The attributes to be returned in the result. You can retrieve all item attributes, specific item attributes, the
    count of matching items, or in the case of an index, some or all of the attributes projected into the index.
    ALL_ATTRIBUTES - Returns all of the item attributes from the specified table or index. If you query a local
    secondary index, then for each matching item in the index, DynamoDB fetches the entire item from the parent table.
    If the index is configured to project all item attributes, then all of the data can be obtained from the local
    secondary index, and no fetching is required"""

    attributes_to_get: Optional[list[str]] = Field(default=UNSET, alias="AttributesToGet")
    """This is a legacy parameter. Use ProjectionExpression instead. For more information, see AttributesToGet in the
    Amazon DynamoDB Developer Guide."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of items to evaluate (not necessarily the number of matching items). If DynamoDB processes the
    number of items up to the limit while processing the results, it stops the operation and returns the matching values
    up to that point, and a key in LastEvaluatedKey to apply in a subsequent operation, so that you can pick up where
    you left off. Also, if the processed dataset size exceeds 1 MB before DynamoDB reaches this limit, it stops the
    operation and returns the matching values up to the limit, and a key in LastEvaluatedKey to apply in a subsequent
    operation to continue the ope"""

    consistent_read: Optional[bool] = Field(default=UNSET, alias="ConsistentRead")
    """Determines the read consistency model: If set to true, then the operation uses strongly consistent reads;
    otherwise, the operation uses eventually consistent reads. Strongly consistent reads are not supported on global
    secondary indexes. If you query a global secondary index with ConsistentRead set to true, you will receive a
    ValidationException."""

    key_conditions: Optional[dict[str, Condition]] = Field(default=UNSET, alias="KeyConditions")
    """This is a legacy parameter. Use KeyConditionExpression instead. For more information, see KeyConditions in the
    Amazon DynamoDB Developer Guide."""

    query_filter: Optional[dict[str, Condition]] = Field(default=UNSET, alias="QueryFilter")
    """This is a legacy parameter. Use FilterExpression instead. For more information, see QueryFilter in the Amazon
    DynamoDB Developer Guide."""

    conditional_operator: Optional[ConditionalOperatorOrStr] = Field(default=UNSET, alias="ConditionalOperator")
    """This is a legacy parameter. Use FilterExpression instead. For more information, see ConditionalOperator in the
    Amazon DynamoDB Developer Guide."""

    scan_index_forward: Optional[bool] = Field(default=UNSET, alias="ScanIndexForward")
    """Specifies the order for index traversal: If true (default), the traversal is performed in ascending order; if
    false, the traversal is performed in descending order. Items with the same partition key value are stored in sorted
    order by sort key. If the sort key data type is Number, the results are stored in numeric order. For type String,
    the results are stored in order of UTF-8 bytes. For type Binary, DynamoDB treats each byte of the binary data as
    unsigned. If ScanIndexForward is true, DynamoDB returns the results in the order in which they are stored (by sort
    key value). This is the default"""

    exclusive_start_key: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="ExclusiveStartKey")
    """The primary key of the first item that this operation will evaluate. Use the value that was returned for
    LastEvaluatedKey in the previous operation. The data type for ExclusiveStartKey must be String, Number, or Binary.
    No set data types are allowed."""

    return_consumed_capacity: Optional[ReturnConsumedCapacityOrStr] = Field(
        default=UNSET, alias="ReturnConsumedCapacity"
    )
    projection_expression: Optional[str] = Field(default=UNSET, alias="ProjectionExpression")
    """A string that identifies one or more attributes to retrieve from the table. These attributes can include scalars,
    sets, or elements of a JSON document. The attributes in the expression must be separated by commas. If no attribute
    names are specified, then all attributes will be returned. If any of the requested attributes are not found, they
    will not appear in the result. For more information, see Accessing Item Attributes in the Amazon DynamoDB Developer
    Guide."""

    filter_expression: Optional[str] = Field(default=UNSET, alias="FilterExpression")
    """A string that contains conditions that DynamoDB applies after the Query operation, but before the data is
    returned to you. Items that do not satisfy the FilterExpression criteria are not returned. A FilterExpression does
    not allow key attributes. You cannot define a filter expression based on a partition key or a sort key. A
    FilterExpression is applied after the items have already been read; the process of filtering does not consume any
    additional read capacity units. For more information, see Filter Expressions in the Amazon DynamoDB Developer
    Guide."""

    key_condition_expression: Optional[str] = Field(default=UNSET, alias="KeyConditionExpression")
    """The condition that specifies the key values for items to be retrieved by the Query action. The condition must
    perform an equality test on a single partition key value. The condition can optionally perform one of several
    comparison tests on a single sort key value. This allows Query to retrieve one item with a given partition key value
    and sort key value, or several items that have the same partition key value but different sort key values. The
    partition key equality test is required, and must be specified in the following format: partitionKeyName =
    :partitionkeyval If you also want to provide"""

    expression_attribute_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ExpressionAttributeNames")
    """One or more substitution tokens for attribute names in an expression. The following are some use cases for using
    ExpressionAttributeNames: To access an attribute whose name conflicts with a DynamoDB reserved word. To create a
    placeholder for repeating occurrences of an attribute name in an expression. To prevent special characters in an
    attribute name from being misinterpreted in an expression. Use the # character in an expression to dereference an
    attribute name. For example, consider the following attribute name: Percentile The name of this attribute conflicts
    with a reserved word, so it can"""

    expression_attribute_values: Optional[dict[str, AttributeValue]] = Field(
        default=UNSET, alias="ExpressionAttributeValues"
    )
    """One or more values that can be substituted in an expression. Use the : (colon) character in an expression to
    dereference an attribute value. For example, suppose that you wanted to check whether the value of the ProductStatus
    attribute was one of the following: Available | Backordered | Discontinued You would first need to specify
    ExpressionAttributeValues as follows: { ":avail":{"S":"Available"}, ":back":{"S":"Backordered"},
    ":disc":{"S":"Discontinued"} } You could then use these values in an expression, such as this: ProductStatus IN
    (:avail, :back, :disc) For more information on expression"""


class QueryInputDict(TypedDict):
    table_name: str
    index_name: NotRequired[str]
    select: NotRequired[SelectOrStr]
    attributes_to_get: NotRequired[list[str]]
    limit: NotRequired[int]
    consistent_read: NotRequired[bool]
    key_conditions: NotRequired[dict[str, ConditionDict]]
    query_filter: NotRequired[dict[str, ConditionDict]]
    conditional_operator: NotRequired[ConditionalOperatorOrStr]
    scan_index_forward: NotRequired[bool]
    exclusive_start_key: NotRequired[dict[str, AttributeValueDict]]
    return_consumed_capacity: NotRequired[ReturnConsumedCapacityOrStr]
    projection_expression: NotRequired[str]
    filter_expression: NotRequired[str]
    key_condition_expression: NotRequired[str]
    expression_attribute_names: NotRequired[dict[str, str]]
    expression_attribute_values: NotRequired[dict[str, AttributeValueDict]]

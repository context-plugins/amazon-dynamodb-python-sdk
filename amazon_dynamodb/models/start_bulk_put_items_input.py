from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.performance_tier_start_bulk_put_items_input import PerformanceTierStartBulkPutItemsInputOrStr
from .input_s3_configuration import InputS3Configuration, InputS3ConfigurationDict
from .output_s3_configuration import OutputS3Configuration, OutputS3ConfigurationDict


class StartBulkPutItemsInput(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that ensures the bulk operation starts no more than one time. During the 8
    hours after the initial request, repeated requests that use the same token and parameters return the same bulk
    operation. If a request reuses the token with different parameters, DynamoDB returns an
    IdempotentParameterMismatchException. If you omit the token, an Amazon Web Services SDK automatically generates
    one."""

    input_s3_configuration: InputS3Configuration = Field(alias="InputS3Configuration")
    output_s3_configuration: OutputS3Configuration = Field(alias="OutputS3Configuration")
    table_name: str = Field(alias="TableName")
    """The name or ARN of the existing DynamoDB table that receives the items."""

    max_write_request_units: Optional[int] = Field(default=UNSET, alias="MaxWriteRequestUnits")
    """The maximum rate, in write request units per second, at which the bulk operation attempts to write. The value
    must be at least 1,024. With this setting, you limit only the bulk operation; the table's provisioned or on-demand
    capacity settings don't change. The actual write rate can be lower."""

    performance_tier: Optional[PerformanceTierStartBulkPutItemsInputOrStr] = Field(
        default=UNSET, alias="PerformanceTier"
    )
    """The performance tier for the bulk operation. Valid values are STANDARD and ACCELERATED. If you don't specify a
    value, the operation uses STANDARD."""


class StartBulkPutItemsInputDict(TypedDict):
    client_token: NotRequired[str]
    input_s3_configuration: InputS3ConfigurationDict
    output_s3_configuration: OutputS3ConfigurationDict
    table_name: str
    max_write_request_units: NotRequired[int]
    performance_tier: NotRequired[PerformanceTierStartBulkPutItemsInputOrStr]

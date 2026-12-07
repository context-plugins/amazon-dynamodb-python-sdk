from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingReason(SdkBaseModel):
    reason: Optional[str] = UNSET
    """The reason for throttling. The throttling reason follows a specific format: ResourceType+OperationType+LimitType:
    Resource Type (What is being throttled): Table or Index Operation Type (What kind of operation): Read or Write Limit
    Type (Why the throttling occurred): ProvisionedThroughputExceeded: The request rate is exceeding the provisioned
    throughput capacity (read or write capacity units) configured for a table or a global secondary index (GSI) in
    provisioned capacity mode. AccountLimitExceeded: The request rate has caused a table or global secondary index (GSI)
    in on-demand mode to exceed"""

    resource: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the DynamoDB table or index that experienced the throttling event."""


class ThrottlingReasonDict(TypedDict):
    reason: NotRequired[str]
    resource: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.sse_type import SseTypeOrStr
from .enums.status_sse_description import StatusSseDescriptionOrStr


class SseDescriptionAmazonDynamoDbTablesApi(SdkBaseModel):
    status: Optional[StatusSseDescriptionOrStr] = Field(default=UNSET, alias="Status")
    """Represents the current state of server-side encryption. The only supported values are: ENABLED - Server-side
    encryption is enabled. UPDATING - Server-side encryption is being updated."""

    sse_type: Optional[SseTypeOrStr] = Field(default=UNSET, alias="SSEType")
    """Server-side encryption type. The only supported value is: KMS - Server-side encryption that uses Key Management
    Service. The key is stored in your account and is managed by KMS (KMS charges apply)."""

    kms_master_key_arn: Optional[str] = Field(default=UNSET, alias="KMSMasterKeyArn")
    """The KMS key ARN used for the KMS encryption."""

    inaccessible_encryption_date_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="InaccessibleEncryptionDateTime"
    )
    """Indicates the time, in UNIX epoch date format, when DynamoDB detected that the table's KMS key was inaccessible.
    This attribute will automatically be cleared when DynamoDB detects that the table's KMS key is accessible again.
    DynamoDB will initiate the table archival process when table's KMS key remains inaccessible for more than seven days
    from this date."""


class SseDescriptionAmazonDynamoDbTablesApiDict(TypedDict):
    status: NotRequired[StatusSseDescriptionOrStr]
    sse_type: NotRequired[SseTypeOrStr]
    kms_master_key_arn: NotRequired[str]
    inaccessible_encryption_date_time: NotRequired[RFC3339DateTime]

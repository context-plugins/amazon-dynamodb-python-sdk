from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sse_type import SseTypeOrStr


class SseSpecification(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether server-side encryption is done using an Amazon Web Services managed key or an Amazon Web
    Services owned key. If enabled (true), server-side encryption type is set to KMS and an Amazon Web Services managed
    key is used (KMS charges apply). If disabled (false) or not specified, server-side encryption is set to Amazon Web
    Services owned key."""

    sse_type: Optional[SseTypeOrStr] = Field(default=UNSET, alias="SSEType")
    """Server-side encryption type. The only supported value is: KMS - Server-side encryption that uses Key Management
    Service. The key is stored in your account and is managed by KMS (KMS charges apply)."""

    kms_master_key_id: Optional[str] = Field(default=UNSET, alias="KMSMasterKeyId")
    """The KMS key that should be used for the KMS encryption. To specify a key, use its key ID, Amazon Resource Name
    (ARN), alias name, or alias ARN. Note that you should only provide this parameter if the key is different from the
    default DynamoDB key alias/aws/dynamodb."""


class SseSpecificationDict(TypedDict):
    enabled: NotRequired[bool]
    sse_type: NotRequired[SseTypeOrStr]
    kms_master_key_id: NotRequired[str]

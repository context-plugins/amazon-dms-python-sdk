from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_quota import AccountQuota, AccountQuotaDict


class DescribeAccountAttributesResponse(SdkBaseModel):
    account_quotas: Optional[list[AccountQuota]] = Field(default=UNSET, alias="AccountQuotas")
    """Account quota information."""

    unique_account_identifier: Optional[str] = Field(default=UNSET, alias="UniqueAccountIdentifier")
    """A unique DMS identifier for an account in a particular Amazon Web Services Region. The value of this identifier
    has the following format: c99999999999. DMS uses this identifier to name artifacts. For example, DMS uses this
    identifier to name the default Amazon S3 bucket for storing task assessment reports in a given Amazon Web Services
    Region. The format of this S3 bucket name is the following: dms-AccountNumber-UniqueAccountIdentifier. Here is an
    example name for this default S3 bucket: dms-111122223333-c44445555666. DMS supports the UniqueAccountIdentifier
    parameter in versions 3.1.4 and lat"""


class DescribeAccountAttributesResponseDict(TypedDict):
    account_quotas: NotRequired[list[AccountQuotaDict]]
    unique_account_identifier: NotRequired[str]

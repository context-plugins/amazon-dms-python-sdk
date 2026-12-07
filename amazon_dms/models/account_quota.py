from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountQuota(SdkBaseModel):
    account_quota_name: Optional[str] = Field(default=UNSET, alias="AccountQuotaName")
    """The name of the DMS quota for this Amazon Web Services account."""

    used: Optional[int] = Field(default=UNSET, alias="Used")
    """The amount currently used toward the quota maximum."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum allowed value for the quota."""


class AccountQuotaDict(TypedDict):
    account_quota_name: NotRequired[str]
    used: NotRequired[int]
    max: NotRequired[int]

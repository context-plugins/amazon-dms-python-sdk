from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCertificateFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCertificateFaultErrorDict(TypedDict):
    message: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCertificateFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCertificateFaultDict(TypedDict):
    message: NotRequired[str]

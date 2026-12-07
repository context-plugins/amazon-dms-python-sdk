from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KmsAccessDeniedFault(SdkBaseModel):
    message: Optional[str] = UNSET


class KmsAccessDeniedFaultDict(TypedDict):
    message: NotRequired[str]

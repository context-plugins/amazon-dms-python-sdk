from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollectorNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class CollectorNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]

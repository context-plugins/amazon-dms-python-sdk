from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollectorNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class CollectorNotFoundFaultDict(TypedDict):
    message: NotRequired[str]

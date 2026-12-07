from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedDependencyFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class FailedDependencyFaultErrorDict(TypedDict):
    message: NotRequired[str]

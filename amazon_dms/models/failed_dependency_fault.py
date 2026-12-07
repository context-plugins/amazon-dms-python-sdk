from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedDependencyFault(SdkBaseModel):
    message: Optional[str] = UNSET


class FailedDependencyFaultDict(TypedDict):
    message: NotRequired[str]

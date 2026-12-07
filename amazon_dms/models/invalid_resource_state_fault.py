from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidResourceStateFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidResourceStateFaultDict(TypedDict):
    message: NotRequired[str]

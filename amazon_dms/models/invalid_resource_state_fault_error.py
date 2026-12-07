from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidResourceStateFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidResourceStateFaultErrorDict(TypedDict):
    message: NotRequired[str]

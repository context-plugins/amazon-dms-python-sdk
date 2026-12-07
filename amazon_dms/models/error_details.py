from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .default_error_details import DefaultErrorDetails, DefaultErrorDetailsDict


class ErrorDetails(SdkBaseModel):
    """Exactly one member is set."""

    default_error_details: Optional[DefaultErrorDetails] = Field(default=UNSET, alias="defaultErrorDetails")


class ErrorDetailsDict(TypedDict):
    default_error_details: NotRequired[DefaultErrorDetailsDict]

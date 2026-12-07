from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LakehouseSettings(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the Lakehouse resource that serves as the target for this endpoint."""


class LakehouseSettingsDict(TypedDict):
    arn: str

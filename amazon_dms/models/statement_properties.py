from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StatementProperties(SdkBaseModel):
    definition: str = Field(alias="Definition")
    """The SQL text of the statement."""


class StatementPropertiesDict(TypedDict):
    definition: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Filter(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the filter as specified for a Describe* or similar operation."""

    values: list[str] = Field(alias="Values")
    """The filter value, which can specify one or more values used to narrow the returned results."""


class FilterDict(TypedDict):
    name: str
    values: list[str]

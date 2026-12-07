from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .statement_properties import StatementProperties, StatementPropertiesDict


class MetadataModelProperties(SdkBaseModel):
    """Exactly one member is set."""

    statement_properties: Optional[StatementProperties] = Field(default=UNSET, alias="StatementProperties")


class MetadataModelPropertiesDict(TypedDict):
    statement_properties: NotRequired[StatementPropertiesDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.origin import OriginOrStr


class DescribeMetadataModelMessage(SdkBaseModel):
    selection_rules: str = Field(alias="SelectionRules")
    """A JSON string that identifies the metadata model to retrieve. For the selection rule format and examples, see
    Selection rules in DMS Schema Conversion. Usage: Accepts source or target selection rules depending on the Origin
    parameter. The server-name in the object locator must match the corresponding data provider. Supports only explicit
    rule actions. Exactly one rule is allowed."""

    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    origin: OriginOrStr = Field(alias="Origin")
    """Specifies whether to retrieve metadata from the source or target tree. Valid values: SOURCE | TARGET"""


class DescribeMetadataModelMessageDict(TypedDict):
    selection_rules: str
    migration_project_identifier: str
    origin: OriginOrStr

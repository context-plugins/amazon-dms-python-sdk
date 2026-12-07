from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.origin import OriginOrStr


class DescribeMetadataModelChildrenMessage(SdkBaseModel):
    selection_rules: str = Field(alias="SelectionRules")
    """A JSON string that identifies the metadata model whose children to retrieve. For the selection rule format and
    examples, see Selection rules in DMS Schema Conversion. Usage: Accepts source or target selection rules depending on
    the Origin parameter. The server-name in the object locator must match the corresponding data provider. Supports
    only explicit rule actions. Exactly one rule is allowed."""

    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    origin: OriginOrStr = Field(alias="Origin")
    """Specifies whether to retrieve metadata from the source or target tree. Valid values: SOURCE | TARGET"""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Specifies the unique pagination token that indicates where the next page should start. If this parameter is
    specified, the response includes only records beyond the marker, up to the value specified by MaxRecords."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of metadata model children to include in the response. If more items exist than the specified
    MaxRecords value, a marker is included in the response so that the remaining results can be retrieved."""


class DescribeMetadataModelChildrenMessageDict(TypedDict):
    selection_rules: str
    migration_project_identifier: str
    origin: OriginOrStr
    marker: NotRequired[str]
    max_records: NotRequired[int]

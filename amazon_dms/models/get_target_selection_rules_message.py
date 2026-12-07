from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTargetSelectionRulesMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    selection_rules: str = Field(alias="SelectionRules")
    """A JSON string that contains the source selection rules to convert into their target counterparts. For the
    selection rule format and examples, see Selection rules in DMS Schema Conversion. Usage: Accepts only source
    selection rules, where server-name in the object locator matches the source data provider. Supports only explicit
    rule actions. Does not support category-name in the object locator. Up to 10 rules are allowed."""


class GetTargetSelectionRulesMessageDict(TypedDict):
    migration_project_identifier: str
    selection_rules: str

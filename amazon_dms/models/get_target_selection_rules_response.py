from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTargetSelectionRulesResponse(SdkBaseModel):
    target_selection_rules: Optional[str] = Field(default=UNSET, alias="TargetSelectionRules")
    """The JSON string representing the counterpart selection rules in the target."""


class GetTargetSelectionRulesResponseDict(TypedDict):
    target_selection_rules: NotRequired[str]

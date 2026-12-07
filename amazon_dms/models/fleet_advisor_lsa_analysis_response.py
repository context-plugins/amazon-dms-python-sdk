from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FleetAdvisorLsaAnalysisResponse(SdkBaseModel):
    lsa_analysis_id: Optional[str] = Field(default=UNSET, alias="LsaAnalysisId")
    """The ID of an LSA analysis run by a Fleet Advisor collector."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of an LSA analysis run by a Fleet Advisor collector."""


class FleetAdvisorLsaAnalysisResponseDict(TypedDict):
    lsa_analysis_id: NotRequired[str]
    status: NotRequired[str]

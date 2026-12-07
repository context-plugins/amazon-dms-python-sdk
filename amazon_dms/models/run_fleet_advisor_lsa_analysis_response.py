from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunFleetAdvisorLsaAnalysisResponse(SdkBaseModel):
    lsa_analysis_id: Optional[str] = Field(default=UNSET, alias="LsaAnalysisId")
    """The ID of the LSA analysis run."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the LSA analysis, for example COMPLETED."""


class RunFleetAdvisorLsaAnalysisResponseDict(TypedDict):
    lsa_analysis_id: NotRequired[str]
    status: NotRequired[str]

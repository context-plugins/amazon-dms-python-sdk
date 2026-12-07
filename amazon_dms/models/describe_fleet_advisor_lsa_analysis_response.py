from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_advisor_lsa_analysis_response import FleetAdvisorLsaAnalysisResponse, FleetAdvisorLsaAnalysisResponseDict


class DescribeFleetAdvisorLsaAnalysisResponse(SdkBaseModel):
    analysis: Optional[list[FleetAdvisorLsaAnalysisResponse]] = Field(default=UNSET, alias="Analysis")
    """A list of FleetAdvisorLsaAnalysisResponse objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged."""


class DescribeFleetAdvisorLsaAnalysisResponseDict(TypedDict):
    analysis: NotRequired[list[FleetAdvisorLsaAnalysisResponseDict]]
    next_token: NotRequired[str]

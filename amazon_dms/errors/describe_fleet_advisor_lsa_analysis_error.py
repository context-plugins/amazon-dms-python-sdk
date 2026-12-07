from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetAdvisorLsaAnalysisErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetAdvisorLsaAnalysisError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetAdvisorLsaAnalysisErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_advisor_lsa_analysis_error_mapper: Final[
    ErrorMapper[DescribeFleetAdvisorLsaAnalysisErrorBody]
] = _DescribeFleetAdvisorLsaAnalysisError()

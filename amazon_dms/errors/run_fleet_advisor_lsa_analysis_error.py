from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RunFleetAdvisorLsaAnalysisErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RunFleetAdvisorLsaAnalysisError:
    def map(self, status_code: int, content: bytes) -> RunFleetAdvisorLsaAnalysisErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


run_fleet_advisor_lsa_analysis_error_mapper: Final[
    ErrorMapper[RunFleetAdvisorLsaAnalysisErrorBody]
] = _RunFleetAdvisorLsaAnalysisError()

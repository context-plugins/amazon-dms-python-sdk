from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeApplicableIndividualAssessmentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeApplicableIndividualAssessmentsError:
    def map(self, status_code: int, content: bytes) -> DescribeApplicableIndividualAssessmentsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_applicable_individual_assessments_error_mapper: Final[
    ErrorMapper[DescribeApplicableIndividualAssessmentsErrorBody]
] = _DescribeApplicableIndividualAssessmentsError()

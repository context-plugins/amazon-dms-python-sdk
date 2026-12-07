from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRecommendationsError:
    def map(self, status_code: int, content: bytes) -> DescribeRecommendationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_recommendations_error_mapper: Final[
    ErrorMapper[DescribeRecommendationsErrorBody]
] = _DescribeRecommendationsError()

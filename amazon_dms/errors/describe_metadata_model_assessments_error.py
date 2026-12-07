from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMetadataModelAssessmentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMetadataModelAssessmentsError:
    def map(self, status_code: int, content: bytes) -> DescribeMetadataModelAssessmentsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_metadata_model_assessments_error_mapper: Final[
    ErrorMapper[DescribeMetadataModelAssessmentsErrorBody]
] = _DescribeMetadataModelAssessmentsError()

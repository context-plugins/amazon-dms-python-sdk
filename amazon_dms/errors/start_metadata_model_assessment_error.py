from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMetadataModelAssessmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMetadataModelAssessmentError:
    def map(self, status_code: int, content: bytes) -> StartMetadataModelAssessmentErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_metadata_model_assessment_error_mapper: Final[
    ErrorMapper[StartMetadataModelAssessmentErrorBody]
] = _StartMetadataModelAssessmentError()

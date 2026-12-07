from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelMetadataModelCreationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelMetadataModelCreationError:
    def map(self, status_code: int, content: bytes) -> CancelMetadataModelCreationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_metadata_model_creation_error_mapper: Final[
    ErrorMapper[CancelMetadataModelCreationErrorBody]
] = _CancelMetadataModelCreationError()

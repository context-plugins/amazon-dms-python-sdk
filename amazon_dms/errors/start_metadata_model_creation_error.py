from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMetadataModelCreationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMetadataModelCreationError:
    def map(self, status_code: int, content: bytes) -> StartMetadataModelCreationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_metadata_model_creation_error_mapper: Final[
    ErrorMapper[StartMetadataModelCreationErrorBody]
] = _StartMetadataModelCreationError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMetadataModelImportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMetadataModelImportError:
    def map(self, status_code: int, content: bytes) -> StartMetadataModelImportErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_metadata_model_import_error_mapper: Final[
    ErrorMapper[StartMetadataModelImportErrorBody]
] = _StartMetadataModelImportError()

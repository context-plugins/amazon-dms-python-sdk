from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMetadataModelConversionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMetadataModelConversionError:
    def map(self, status_code: int, content: bytes) -> StartMetadataModelConversionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_metadata_model_conversion_error_mapper: Final[
    ErrorMapper[StartMetadataModelConversionErrorBody]
] = _StartMetadataModelConversionError()

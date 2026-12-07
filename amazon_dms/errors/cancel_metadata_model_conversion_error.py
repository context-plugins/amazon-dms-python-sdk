from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelMetadataModelConversionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelMetadataModelConversionError:
    def map(self, status_code: int, content: bytes) -> CancelMetadataModelConversionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_metadata_model_conversion_error_mapper: Final[
    ErrorMapper[CancelMetadataModelConversionErrorBody]
] = _CancelMetadataModelConversionError()

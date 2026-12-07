from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyConversionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyConversionConfigurationError:
    def map(self, status_code: int, content: bytes) -> ModifyConversionConfigurationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_conversion_configuration_error_mapper: Final[
    ErrorMapper[ModifyConversionConfigurationErrorBody]
] = _ModifyConversionConfigurationError()

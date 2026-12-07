from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyDataProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyDataProviderError:
    def map(self, status_code: int, content: bytes) -> ModifyDataProviderErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_data_provider_error_mapper: Final[ErrorMapper[ModifyDataProviderErrorBody]] = _ModifyDataProviderError()

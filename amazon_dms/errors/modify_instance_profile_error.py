from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyInstanceProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyInstanceProfileError:
    def map(self, status_code: int, content: bytes) -> ModifyInstanceProfileErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_instance_profile_error_mapper: Final[ErrorMapper[ModifyInstanceProfileErrorBody]] = _ModifyInstanceProfileError()

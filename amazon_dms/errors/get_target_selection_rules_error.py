from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTargetSelectionRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTargetSelectionRulesError:
    def map(self, status_code: int, content: bytes) -> GetTargetSelectionRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_target_selection_rules_error_mapper: Final[
    ErrorMapper[GetTargetSelectionRulesErrorBody]
] = _GetTargetSelectionRulesError()

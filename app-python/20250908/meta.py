from dataclasses import dataclass, asdict
from typing import Self


@dataclass
class FileMeta(object):
    case_name: str
    case_type: str
    start_time: str
    end_time: str
    cost: float

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def to_class(cls, content: dict) -> Self:
        return FileMeta(**content)


@dataclass
class ExcelMeta(object):
    case_name: str
    case_type: str
    start_time: str
    end_time: str
    cost: float

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def to_class(cls, content: dict) -> Self:
        return ExcelMeta(**content)

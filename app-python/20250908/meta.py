from dataclasses import dataclass, asdict
from typing import Self


# 文件信息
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


# 明细信息
@dataclass
class ExcelData(object):
    case_name: str
    case_type: str
    start_time: str
    end_time: str
    cost: float

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def to_class(cls, content: dict) -> Self:
        return ExcelData(**content)


# 汇总信息
@dataclass
class ExcelMeta(object):
    case_name: str
    case_type: str
    p50: float
    p90: float
    p99: float

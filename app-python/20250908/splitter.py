from typing import Any

from meta import FileMeta
from parser import Parser
from datetime import datetime


class Splitter(object):
    """
    将文件按照规则切分成多个文件
    """

    @staticmethod
    def go(file: str) -> dict[str, list[str]]:
        """
        文件切分逻辑
        """
        # <new_file_name|new_dir_name, file_content>
        table: dict[str, list[str]] = dict()
        idx: int = 0
        with open(file, mode='r', encoding='utf-8') as fp:
            name: str = "tmp"
            for line in fp:
                line = line.strip()

                if Parser.is_start(line):
                    idx = idx + 1
                    name = f"file-name-{idx}"
                    table[name] = list()
                    table[name].append(line)

                elif Parser.is_end(line):
                    table[name].append(line)

                elif Parser.is_step(line):
                    table[name].append(line)

        return table

    @staticmethod
    def to(lines: list[str]) -> tuple[FileMeta, list[str]]:
        """
        剔除不需要的文件内容
        提取文件的 metadata
        """

        table: dict[str, Any] = {
            "case_name": "",
            "case_type": "",
            "start_time": "",
            "end_time": "",
            "cost": 0.00,
        }

        for line in lines:
            if Parser.is_start(line):
                table["case_name"] = Parser.get_case_name(line)
                table["start_time"] = Parser.get_case_time(line)
                table["case_type"] = Parser.get_case_type(line)

            elif Parser.is_end(line):
                table["end_time"] = Parser.get_case_time(line)

        t_format = "%Y-%m-%d %H:%M:%S"
        start = datetime.strptime(table["start_time"], t_format)
        end = datetime.strptime(table["end_time"], t_format)
        table["cost"] = round(end.timestamp() - start.timestamp(), 2)
        return FileMeta.to_class(table), lines

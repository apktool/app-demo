import json
from typing import Any

from meta import FileMeta, ExcelMeta


class Extractor(object):
    @staticmethod
    def go(meta_file: str, data_file: str) -> ExcelMeta:
        """
        :param meta_file: meta 文件名
        :param data_file: data 文件名
        """
        table: dict[str, Any] = {
            "case_name": "",
            "case_type": "",
            "start_time": "",
            "end_time": "",
            "cost": 0.00,
        }

        with open(meta_file, 'r', encoding='utf-8') as fp:
            content = json.load(fp)
            file_meta = FileMeta.to_class(content)

        with open(data_file, 'r', encoding='utf-8') as fp:
            for line in fp:
                # 结合 file_meta 填充 table
                pass

        return ExcelMeta.to_class(table)

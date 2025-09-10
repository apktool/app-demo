import json
from typing import Any

from meta import FileMeta, ExcelData


class Extractor(object):
    @staticmethod
    def go(meta_file: str, data_file: str) -> ExcelData:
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
            table["case_name"] = file_meta.case_name
            table["case_type"] = file_meta.case_type
            table["start_time"] = file_meta.start_time
            table["end_time"] = file_meta.end_time
            table["cost"] = file_meta.cost

        with open(data_file, 'r', encoding='utf-8') as fp:
            for line in fp:
                # 结合 file_meta 填充 table
                pass

        return ExcelData.to_class(table)

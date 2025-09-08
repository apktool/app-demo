import json
import os
import shutil
from typing import Any

import pandas as pd

from extractor import Extractor
from meta import ExcelMeta
from splitter import Splitter
from util import get_files
from logger_setup import logger

RESOURCE_DIR: str = "/home/li-pc/Workspace/app-demo/app-python/20250908/resources"


def step1():
    """
    拆分文件
    """
    # 初始化目录
    raw_log_dir: str = os.path.join(RESOURCE_DIR, "logs")
    split_log_dir: str = os.path.join(RESOURCE_DIR, "splits")

    if os.path.exists(split_log_dir):
        shutil.rmtree(split_log_dir)
    os.makedirs(split_log_dir)

    all_files: list[str] = get_files(raw_log_dir, lambda f: f.endswith(".log"))
    for file in all_files:
        splits_table: dict[str, list[str]] = Splitter.go(file)

        for name, lines in splits_table.items():
            meta, content = Splitter.to(lines)

            # 保存日志
            log_file_path: str = os.path.join(split_log_dir, f"{name}.data.log")
            with open(log_file_path, "w", encoding="utf-8") as fp1:
                for line in content:
                    fp1.write(line)
                    fp1.write("\n")

            # 保存元数据
            meta_file_path: str = os.path.join(split_log_dir, f"{name}.meta.json")
            with open(meta_file_path, "w", encoding="utf-8") as fp2:
                json.dump(meta.to_dict(), fp2, ensure_ascii=False, indent=4)


def step2():
    """
    从文件中提取需要的内容
    保存到 excel 中
    """
    raw_log_dir: str = os.path.join(RESOURCE_DIR, "splits")
    excel_file: str = os.path.join(raw_log_dir, "result.xlsx")

    table: dict[str, list[Any]] = {
        "用例名称": [],
        "用例类型": [],
        "开始时间": [],
        "结束时间": [],
        "耗时": []
    }

    all_data_files: list[str] = get_files(raw_log_dir, lambda f: f.endswith(".data.log"))
    all_meta_files: list[str] = get_files(raw_log_dir, lambda f: f.endswith(".meta.json"))
    if len(all_data_files) != len(all_meta_files):
        logger.error("the number of data files and meta are not equal")
        return

    for i in range(len(all_data_files)):
        meta_file = all_meta_files[i]
        data_file = all_data_files[i]

        # 构造出1行数据
        meta: ExcelMeta = Extractor.go(meta_file, data_file)
        table["用例名称"].append(meta.case_name)
        table["用例类型"].append(meta.case_type)
        table["开始时间"].append(meta.start_time)
        table["结束时间"].append(meta.end_time)
        table["耗时"].append(meta.cost)

    df = pd.DataFrame(table)
    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="明细数据", index=False)


if __name__ == '__main__':
    logger.info("---- step01 ----")
    step1()
    logger.info("---- step02 ----")
    step2()

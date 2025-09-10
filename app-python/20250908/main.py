import json
import os
import shutil
from typing import Any

import pandas as pd

from extractor import Extractor
from logger_setup import logger
from meta import ExcelData
from splitter import Splitter
from stats import statistic
from util import get_files

RESOURCE_DIR: str = "/home/li-pc/Workspace/app-demo/app-python/20250908/resources"


def step1():
    """
    拆分文件，将 log 拆分为 *.data.log 和 *.meta.json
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
    通过 *.data.log 和 *.meta.json 构建 excel
    """
    raw_log_dir: str = os.path.join(RESOURCE_DIR, "splits")
    excel_file: str = os.path.join(RESOURCE_DIR, "result.xlsx")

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
        meta: ExcelData = Extractor.go(meta_file, data_file)
        table["用例名称"].append(meta.case_name)
        table["用例类型"].append(meta.case_type)
        table["开始时间"].append(meta.start_time)
        table["结束时间"].append(meta.end_time)
        table["耗时"].append(meta.cost)

    df = pd.DataFrame(table)
    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="明细数据", index=False)


def step3():
    excel_file: str = os.path.join(RESOURCE_DIR, "result.xlsx")
    df = pd.read_excel(excel_file, sheet_name="明细数据")

    tmp: dict[str, list[float]] = {}
    for idx, row in df.iterrows():
        name = row["用例名称"]
        if name not in tmp:
            tmp[name] = []
        tmp[name].append(row["耗时"])

    table: dict[str, list[Any]] = {
        "用例名称": [],
        "p50": [],
        "p90": [],
        "p99": []
    }

    for key, value in tmp.items():
        stat = statistic(value)
        table["用例名称"].append(key)
        table["p50"].append(stat.p50)
        table["p90"].append(stat.p90)
        table["p99"].append(stat.p99)

    df1 = pd.DataFrame(table)

    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="明细数据", index=False)
        df1.to_excel(writer, sheet_name="汇总数据", index=False)


if __name__ == '__main__':
    logger.info("---- step01 | 精简文件 ----")
    step1()
    logger.info("---- step02 | excel 明细 ----")
    step2()
    logger.info("---- step03 | excel 汇总 ----")
    step3()

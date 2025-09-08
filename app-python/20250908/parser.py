class Parser(object):
    """
    从文件中提取指定行
    """

    @staticmethod
    def is_start(line: str) -> bool:
        line = line.strip()
        splits = line.split("|")

        if len(splits) < 3:
            return False

        line_start = splits[2].index("-") + 1
        return splits[2][line_start:].strip().startswith("start")

    @staticmethod
    def is_end(line: str) -> bool:
        line = line.strip()
        splits = line.split("|")

        if len(splits) < 3:
            return False

        line_start = splits[2].index("-") + 1
        return splits[2][line_start:].strip().startswith("end")

    @staticmethod
    def is_step(line: str) -> bool:
        line = line.strip()
        splits = line.split("|")

        if len(splits) < 3:
            return False

        line_start = splits[2].index("-") + 1
        return splits[2][line_start:].strip().startswith("step")

    @staticmethod
    def get_case_name(line: str) -> str:
        pos = line.index("app=")
        if pos != -1:
            t = line[pos + 4:].index(",")
            if t != -1:
                return line[pos + 4: pos + 4 + t]

        return ""

    @staticmethod
    def get_case_type(line: str) -> str:
        pos = line.index("type=")
        if pos != -1:
            return line[pos + 5:]
        return ""

    @staticmethod
    def get_case_time(line: str) -> str:
        return line[:19]

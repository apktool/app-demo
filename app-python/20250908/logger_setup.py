import logging
import os
import sys
from datetime import timedelta

from loguru import logger

base_path = os.path.dirname(__file__)
__log_path = os.path.join(base_path, "logs")
__log_consul_level = "INFO"
__log_file_level = "DEBUG"
__log_file_max_size = 100
__log_file_keep_days = 3
__log_file_compress = False
__log_file_rotation = "size"
__log_mod = "file"


class InterceptHandler(logging.Handler):
    def emit(self, record):
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        logger.opt(depth=6, exception=record.exc_info).log(level, record.getMessage())


def configure_logging():
    os.makedirs(__log_path, exist_ok=True)
    logger.remove()

    logger.add(
        sys.stdout,
        level=__log_consul_level,
        format="<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | <level>{level: <8}</level> | <cyan>{name}:{line}</cyan> - <level>{message}</level>",
        filter=lambda record: record["name"] != "elasticsearch7.connection.base",
    )

    logger.add(
        os.path.join(__log_path, "{time:YYYY-MM-DD}.log"),
        level=__log_file_level,
        rotation=__log_file_max_size * 1024 * 1024,
        retention=timedelta(seconds=__log_file_keep_days),
        compression="gz" if __log_file_compress else None,
        enqueue=True
    )


logging.basicConfig(handlers=[InterceptHandler()], level=0, force=True)
configure_logging()

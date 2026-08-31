import logging
import os
from datetime import datetime
from pprint import pformat


def setup_logger():
    os.makedirs("logs", exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    log_file = (
        f"logs/session_{timestamp}.log"
    )

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s\n%(message)s\n",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    return logging.getLogger(__name__), log_file


def log_messages(messages):
    logging.info(
        "MESSAGES:\n%s",
        pformat(
            messages,
            sort_dicts=False
        )
    )
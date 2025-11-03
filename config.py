import logging.config
import os
from pathlib import Path


##------- BASE_DIR = root of project
BASE_DIR = Path(__file__).resolve().parent #up 0 level
BASE_DIR = Path(BASE_DIR, "").as_posix()
print(f"BASE_DIR: {BASE_DIR}")

##------- Config dir (where logging.conf lives)
CONFIG_DIR = Path(BASE_DIR, "config").as_posix()
print(f"CONFIG_DIR: {CONFIG_DIR}")
CERT_PATH = Path(CONFIG_DIR, "certs", "lichess_chain.pem")

##------- TEMP/log (as posix to avoid Windows backslash issues)
# LOG_DIR = Path(BASE_DIR, "TEMP", "log").as_posix()
# print(f"LOG_DIR: {LOG_DIR}")
# os.makedirs(LOG_DIR, exist_ok=True)
# logging.config.fileConfig(Path(CONFIG_DIR, 'logging.conf'), defaults={'logDir': LOG_DIR})
# logging.info(f"###---- CONFIG_DIR: {CONFIG_DIR}")

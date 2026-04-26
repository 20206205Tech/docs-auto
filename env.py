from environs import Env
from loguru import logger

env = Env()
logger.info("Loading environment variables...")


PAT = env.str("PAT")

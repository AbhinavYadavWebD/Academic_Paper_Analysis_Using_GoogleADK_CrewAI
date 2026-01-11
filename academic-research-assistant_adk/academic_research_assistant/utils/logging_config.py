import logging
import os
from datetime import datetime
from logging.handlers import RotatingFileHandler

LOG_DIR = "logs"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

class LoggerManager:
    """Centralized logger setup for the research assistant."""

    def __init__(self, agent_name):
        self.agent_name = agent_name
        self.logger = logging.getLogger(agent_name)
        if not self.logger.handlers:
            # Use a rotating file handler so logs don't grow indefinitely
            log_file = os.path.join(LOG_DIR, f"{agent_name}_{datetime.now().strftime('%Y%m%d')}.log")
            handler = RotatingFileHandler(log_file, maxBytes=5 * 1024 * 1024, backupCount=5, encoding='utf-8')
            formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
            handler.setFormatter(formatter)
            handler.setLevel(logging.INFO)
            self.logger.addHandler(handler)
            self.logger.setLevel(logging.INFO)
            # Prevent the log messages from being propagated to the root logger
            self.logger.propagate = False

    def get_logger(self):
        return self.logger


def get_agent_logger(agent_name):
    """Convenience function for getting a logger instance."""
    return LoggerManager(agent_name).get_logger()

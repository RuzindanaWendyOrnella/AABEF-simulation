import logging
import os
import json
from datetime import datetime


def configure_logging(log_dir: str = None):
    log_dir = log_dir or os.path.join(os.getcwd(), "logs")
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, "agent.log")
    logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(levelname)s %(name)s: %(message)s")
    # also add a file handler
    fh = logging.FileHandler(log_path)
    fh.setFormatter(logging.Formatter("[%(asctime)s] %(levelname)s %(name)s: %(message)s"))
    logging.getLogger().addHandler(fh)


def write_audit(event: dict, log_dir: str = None):
    log_dir = log_dir or os.path.join(os.getcwd(), "logs")
    os.makedirs(log_dir, exist_ok=True)
    path = os.path.join(log_dir, "audit.jsonl")
    with open(path, "a", encoding="utf-8") as f:
        obj = {"timestamp": datetime.utcnow().isoformat() + "Z", **event}
        f.write(json.dumps(obj) + "\n")


import csv
import json
import os
from datetime import datetime
from typing import Any, Dict, List


class ProvenanceStore:
    def __init__(self, log_dir: str = None):
        self.entries: List[Dict[str, Any]] = []
        self.log_dir = log_dir or os.path.join(os.getcwd(), "logs")
        os.makedirs(self.log_dir, exist_ok=True)
        self.jsonl_path = os.path.join(self.log_dir, "provenance.jsonl")

    def record(self, item_id: str, source: Dict[str, Any], action: str, metadata: Dict[str, Any] = None):
        entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "item_id": item_id,
            "action": action,
            "source": source,
            "metadata": metadata or {},
        }
        self.entries.append(entry)
        with open(self.jsonl_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")

    def export_csv(self, csv_path: str):
        keys = ["timestamp", "item_id", "action", "source", "metadata"]
        with open(csv_path, "w", newline='', encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=keys)
            writer.writeheader()
            for e in self.entries:
                row = {k: json.dumps(e[k]) if isinstance(e[k], (dict, list)) else e[k] for k in keys}
                writer.writerow(row)

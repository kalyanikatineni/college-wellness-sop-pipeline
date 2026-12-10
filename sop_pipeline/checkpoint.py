
import json
import hashlib
from pathlib import Path


class CheckpointManager:

    def __init__(self, file_path="checkpoints/run_state.json"):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def calculate_hash(self, data):
        content = json.dumps(data, sort_keys=True)
        return hashlib.sha256(content.encode("utf-8")).hexdigest()

    def save(self, data):
        checkpoint = {
            "data": data,
            "sha256": self.calculate_hash(data)
        }

        temp_path = self.file_path.with_suffix(".tmp")

        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(checkpoint, file, indent=4)

        temp_path.replace(self.file_path)

    def load(self):
        if not self.file_path.exists():
            return None

        with open(self.file_path, "r", encoding="utf-8") as file:
            checkpoint = json.load(file)

        data = checkpoint["data"]
        expected_hash = checkpoint["sha256"]

        if self.calculate_hash(data) != expected_hash:
            raise ValueError("Checkpoint integrity check failed")

        return data

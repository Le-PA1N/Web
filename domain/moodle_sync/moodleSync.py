from dataclasses import dataclass
from typing import Any


@dataclass
class MoodleSync:
    json_response: dict[str, Any]

    def if_moodle_sync(self) -> bool:
        return bool(self.json_response)

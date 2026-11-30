from dataclasses import dataclass
from typing import Any


@dataclass
class Tracker:
    title: str
    url: str
    is_completed: bool

    @classmethod
    def if_tracker(cls, json_response: dict[str, Any]) -> "Tracker":
        return cls(
            title=json_response["title"],
            url=json_response["url"],
            is_completed=json_response["is_completed"],
        )

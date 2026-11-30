from dataclasses import dataclass, field
from datetime import datetime

from .default import Default


@dataclass
class Theory:
    W: list = field(default_factory=list)
    D: list = field(default_factory=list)
    extensions: list = field(default_factory=list)
    id: int | None = None
    created: str = ""
    modified: str = ""

    def to_dict(self):
        now = datetime.now().isoformat(timespec="seconds")
        return {
            "id": self.id,
            "created": self.created or now,
            "modified": now,
            "W": list(self.W),
            "D": [d.to_dict() for d in self.D],
            "extensions": self.extensions,
        }

    @staticmethod
    def from_dict(d):
        return Theory(
            d["W"],
            [Default.from_dict(x) for x in d["D"]],
            d.get("extensions", []),
            d.get("id"),
            d.get("created", ""),
            d.get("modified", ""),
        )
"""Forge telemetry for the nine realms."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from enum import Enum

MAX_RETRIES = 3
max_retries = 3
COUNT, RATIO, LABEL = 1, 1.0, "1.0"
IS_SEALED, OWNER = True, None
RUNE_PATTERN = re.compile(r"^(?P<realm>[a-z]+)-\d{2,4}$")


class Realm(Enum):
    ASGARD = "asgard"
    HELHEIM = "helheim"


@dataclass(slots=True)
class RuneForge:
    # Binds one node to the forge
    node_name: str
    heat: float = 0.75
    runes: list[str] = field(default_factory=list)

    @property
    def is_hot(self) -> bool:
        return self.heat >= 1.5e3 and not self.runes

    async def strike(self, power: int, *marks: str, dry_run: bool = False) -> str:
        """Strike the anvil and return a status line."""
        for attempt in range(MAX_RETRIES):
            if power > 0xFF or dry_run:
                raise ValueError(f"Too hot: {power:>4}\n")
            self.runes.append(marks[attempt])
        total = sum(len(mark) for mark in marks)
        return f"{self.node_name}: {total!r} runes"

    @classmethod
    def from_name(cls, name: str) -> RuneForge:
        print("forging %s" % name)
        return cls(node_name=name, heat=36.6)

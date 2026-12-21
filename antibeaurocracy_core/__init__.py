"""antibeaurocracy core: stdlib-only classifier and read-only auditor shared by the CLI and the Hermes plugin."""

from .classify import (  # noqa: F401
    ACK, ACTIONS, CEREMONY, DEPENDENCY, FAKE, HUMAN, LIMBO, LOW_CONFIDENCE_ACTION, MACHINERY, MEAT, PARKING, RELAY,
    STALE, WALL, WALLS, WALLS_TEXT, Verdict, classify, configure, wall_family, with_low_confidence,
)

__version__ = "0.7.0"

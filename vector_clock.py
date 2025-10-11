# vector_clock.py
from typing import Dict, Union

class VectorClock:
    def __init__(self, clock: Dict[str, int] = None):
        # internal dict mapping node -> counter
        self.clock = dict(clock) if clock else {}

    def increment(self, node: str) -> None:
        """Increment this node's counter by 1."""
        self.clock[node] = self.clock.get(node, 0) + 1

    def update(self, other: Union['VectorClock', Dict[str, int]], increment_server=False) -> Dict[str, int]:
        """
        Merge another clock into this one (element-wise max).
        Optionally increment 'server' time if increment_server=True.
        """
        other_map = other.clock if isinstance(other, VectorClock) else dict(other)
        for k, v in other_map.items():
            self.clock[k] = max(self.clock.get(k, 0), v)

        # only bump server's clock when explicitly requested
        if increment_server:
            self.clock["server"] = self.clock.get("server", 0) + 1

        return self.to_dict()

    def compare(self, other: Union['VectorClock', Dict[str, int]]) -> str:
        """
        Compare two vector clocks.
        Returns one of:
          - "equal (=)"
          - "happens-before (→)"   (self < other)
          - "happens-after (←)"    (self > other)
          - "concurrent (‖)"
        """
        other_map = other.clock if isinstance(other, VectorClock) else dict(other)
        keys = set(self.clock.keys()) | set(other_map.keys())

        less = False   # self has strictly smaller component somewhere
        greater = False  # self has strictly greater component somewhere

        for k in keys:
            a = self.clock.get(k, 0)
            b = other_map.get(k, 0)
            if a < b:
                less = True
            elif a > b:
                greater = True
            # if equal -> nothing to set

        if not less and not greater:
            return "equal (=)"
        if less and not greater:
            return "happens-before (→)"
        if greater and not less:
            return "happens-after (←)"
        return "concurrent (‖)"

    def to_dict(self) -> Dict[str, int]:
        return dict(self.clock)

    def __repr__(self):
        return f"VectorClock({self.clock})"

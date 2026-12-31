"""Round-robin ordering for a snapshot of LocalServe request queues."""

from collections import deque
from collections.abc import Iterator, Mapping, Sequence


def round_robin(
    queues: Mapping[str, Sequence[str]],
) -> Iterator[tuple[str, str]]:
    """Yield one request per nonempty queue per round, in mapping order."""
    active = deque((group, deque(requests)) for group, requests in queues.items() if requests)
    while active:
        group, pending = active.popleft()
        request = pending.popleft()
        if pending:
            active.append((group, pending))
        yield group, request


if __name__ == "__main__":
    queues = {"Class A": ["A1", "A2", "A3"], "Class B": ["B1"]}
    for group, request in round_robin(queues):
        print(f"{group}: {request}")

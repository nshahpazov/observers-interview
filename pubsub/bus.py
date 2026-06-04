from typing import Any

from .result import PublishResult
from .subscription import Subscription


def _matches_subscription(pattern: str, event_name: str) -> bool:
    if pattern == "*":
        return True
    if pattern == event_name:
        return True
    if pattern.endswith(".*"):
        return event_name.startswith(pattern[:-1])
    return False


class EventBus:
    def __init__(self) -> None:
        self._subscribers: dict[str, list] = {}

    def subscribe(self, event_name: str, handler):
        self._subscribers.setdefault(event_name, []).append(handler)
        return Subscription(event_name, handler, self)

    def _unsubscribe(self, event_name: str, handler) -> None:
        self._subscribers.pop(event_name, None)

    def publish(self, event_name: str, payload: Any) -> PublishResult:
        event = {"name": event_name, "payload": payload}
        result = PublishResult()

        for pattern, handlers in self._subscribers.items():
            if _matches_subscription(pattern, event_name):
                for handler in handlers:
                    handler(event)
                    result.delivered += 1

        return result

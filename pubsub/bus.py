from typing import Any

from .subscription import Subscription


class EventBus:
    def __init__(self) -> None:
        self._subscribers: dict[str, list] = {}

    def subscribe(self, event_name: str, handler):
        self._subscribers.setdefault(event_name, []).append(handler)
        return Subscription(event_name, handler, self)

    def _unsubscribe(self, event_name: str, handler) -> None:
        self._subscribers.pop(event_name, None)

    def publish(self, event_name: str, payload: Any) -> None:
        for handler in self._subscribers.get(event_name, []):
            handler(payload)

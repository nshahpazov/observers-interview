from typing import Any

class EventBus:
    def __init__(self) -> None:
        self._subscribers: dict[str, list] = {}

    def subscribe(self, event_name: str, handler):
        self._subscribers.setdefault(event_name, []).append(handler)
        return handler

    def publish(self, event_name: str, payload: Any) -> None:
        for handler in self._subscribers.get(event_name, []):
            handler()

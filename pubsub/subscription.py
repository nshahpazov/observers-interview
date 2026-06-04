class Subscription:
    def __init__(self, event_name: str, handler, bus) -> None:
        self.event_name = event_name
        self.handler = handler
        self._bus = bus
        self._active = True

    def unsubscribe(self) -> None:
        if self._active:
            self._active = False
            self._bus._unsubscribe(self.event_name, self.handler)

    @property
    def active(self) -> bool:
        return self._active

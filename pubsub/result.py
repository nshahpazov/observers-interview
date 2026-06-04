class PublishResult:
    def __init__(self, delivered: int = 0, failed: int = 0, errors: list[dict] | None = None) -> None:
        self.delivered = delivered
        self.failed = failed
        self.errors = errors or []

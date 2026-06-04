from pubsub import EventBus, PublishResult


def test_one_failing_subscriber_does_not_stop_others() -> None:
    bus = EventBus()
    calls = []

    def handler_a(event):
        calls.append("a")

    def handler_b(event):
        calls.append("b")
        raise RuntimeError("boom")

    def handler_c(event):
        calls.append("c")

    bus.subscribe("user.created", handler_a)
    bus.subscribe("user.created", handler_b)
    bus.subscribe("user.created", handler_c)

    result = bus.publish("user.created", {"id": 1})

    assert calls == ["a", "b", "c"]
    assert isinstance(result, PublishResult)


def test_publish_result_counts_successes_and_failures() -> None:
    bus = EventBus()

    def handler_a(event):
        pass

    def handler_b(event):
        raise ValueError("failed")

    bus.subscribe("user.created", handler_a)
    bus.subscribe("user.created", handler_b)

    result = bus.publish("user.created", {"id": 1})

    assert result.delivered == 1
    assert result.failed == 1


def test_publish_result_contains_error_details() -> None:
    bus = EventBus()

    def handler(event):
        raise RuntimeError("bad")

    bus.subscribe("user.created", handler)
    result = bus.publish("user.created", {"id": 1})

    assert len(result.errors) == 1
    error = result.errors[0]
    assert error["event_name"] == "user.created"
    assert error["handler"] is handler
    assert isinstance(error["exception"], RuntimeError)


def test_publish_result_for_no_subscribers() -> None:
    bus = EventBus()

    result = bus.publish("user.created", {"id": 1})

    assert isinstance(result, PublishResult)
    assert result.delivered == 0
    assert result.failed == 0
    assert result.errors == []

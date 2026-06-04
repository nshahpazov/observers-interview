from pubsub import EventBus


def test_publish_calls_subscriber_with_payload() -> None:
    bus = EventBus()
    captured = {}

    def handler(payload):
        captured["payload"] = payload

    bus.subscribe("user.created", handler)
    bus.publish("user.created", {"id": 1})

    assert captured["payload"] == {"id": 1}


def test_publish_without_subscribers_does_not_fail() -> None:
    bus = EventBus()
    bus.publish("order.created", {"id": 2})

from pubsub import EventBus, Subscription


def test_publish_notifies_all_subscribers() -> None:
    bus = EventBus()
    calls = []

    def handler_a(payload):
        calls.append(("a", payload))

    def handler_b(payload):
        calls.append(("b", payload))

    bus.subscribe("user.created", handler_a)
    bus.subscribe("user.created", handler_b)
    bus.publish("user.created", {"id": 1})

    assert calls == [("a", {"id": 1}), ("b", {"id": 1})]


def test_subscribe_returns_subscription_instance() -> None:
    bus = EventBus()

    subscription = bus.subscribe("user.created", lambda payload: None)

    assert isinstance(subscription, Subscription)
    assert subscription.active is True


def test_unsubscribe_removes_only_that_subscriber() -> None:
    bus = EventBus()
    calls = []

    def handler_a(payload):
        calls.append("a")

    def handler_b(payload):
        calls.append("b")

    sub_a = bus.subscribe("user.created", handler_a)
    bus.subscribe("user.created", handler_b)
    sub_a.unsubscribe()
    bus.publish("user.created", {"id": 1})

    assert calls == ["b"]


def test_unsubscribe_is_idempotent() -> None:
    bus = EventBus()

    def handler(payload):
        pass

    subscription = bus.subscribe("user.created", handler)
    subscription.unsubscribe()
    subscription.unsubscribe()

    assert subscription.active is False

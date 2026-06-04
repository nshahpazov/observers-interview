from pubsub import EventBus


def test_exact_subscription_still_works() -> None:
    bus = EventBus()
    events = []

    def handler(event):
        events.append(event)

    bus.subscribe("user.created", handler)
    bus.publish("user.created", {"id": 1})

    assert events == [{"name": "user.created", "payload": {"id": 1}}]


def test_wildcard_subscriber_receives_matching_events() -> None:
    bus = EventBus()
    events = []

    def handler(event):
        events.append(event)

    bus.subscribe("user.*", handler)
    bus.publish("user.created", {"id": 1})

    assert events == [{"name": "user.created", "payload": {"id": 1}}]


def test_wildcard_subscriber_does_not_receive_non_matching_events() -> None:
    bus = EventBus()
    events = []

    def handler(event):
        events.append(event)

    bus.subscribe("user.*", handler)
    bus.publish("order.created", {"id": 2})

    assert events == []


def test_global_wildcard_receives_all_events() -> None:
    bus = EventBus()
    events = []

    def handler(event):
        events.append(event)

    bus.subscribe("*", handler)
    bus.publish("user.created", {"id": 1})
    bus.publish("order.deleted", {"id": 2})

    assert events == [
        {"name": "user.created", "payload": {"id": 1}},
        {"name": "order.deleted", "payload": {"id": 2}},
    ]


def test_wildcard_subscriber_does_not_receive_deeper_events() -> None:
    bus = EventBus()
    events = []

    def handler(event):
        events.append(event)

    bus.subscribe("user.*", handler)
    bus.publish("user.created.extra", {"id": 3})

    assert events == []

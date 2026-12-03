"""Signal router: dispatch typed signals to registered handlers."""


class SignalRouter:
    def __init__(self):
        self._handlers = []

    def subscribe(self, signal_type, handler, priority=0):
        self._handlers.append((priority, signal_type, handler))
        self._handlers.sort(key=lambda item: item[0], reverse=True)

    def dispatch(self, signal_type, payload):
        delivered = 0
        for _, registered_type, handler in self._handlers:
            if registered_type == signal_type:
                handler(payload)
                delivered += 1
        return delivered

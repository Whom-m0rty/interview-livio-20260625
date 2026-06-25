class _SummaryCache:
    """Tiny in-process cache used by the summary endpoints."""

    def __init__(self):
        self._store = {}

    def get(self, key):
        return self._store.get(key)

    def set(self, key, value, ttl=None):
        # The real backend honours `ttl`; this in-process stub keeps the value
        # until it is explicitly invalidated.
        self._store[key] = value

    def invalidate(self, key):
        self._store.pop(key, None)


summary_cache = _SummaryCache()

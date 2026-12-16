
class ChainHashMap:
    def __init__(self, size=8):
        self.buckets = [[] for _ in range(size)]
        self.n = 0

    def _bucket(self, key):
        return self.buckets[hash(key) % len(self.buckets)]

    def put(self, key, value):
        b = self._bucket(key)
        for i, (k, _) in enumerate(b):
            if k == key:
                b[i] = (key, value)
                return
        b.append((key, value))
        self.n += 1
        if self.n > 0.75 * len(self.buckets):
            self._resize()

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            if k == key:
                return v
        return default

    def _resize(self):
        old = self.buckets
        self.buckets = [[] for _ in range(len(old) * 2)]
        self.n = 0
        for b in old:
            for k, v in b:
                self.put(k, v)
        
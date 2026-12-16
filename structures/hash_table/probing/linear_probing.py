class LinearProbingMap:
    EMPTY, DELETED = object(), object()

    def __init__(self, size=8):
        self.keys = [self.EMPTY] * size
        self.vals = [None] * size
        self.n = 0   # занятые + DELETED

    def put(self, key, value):
        if (self.n + 1) > 0.5 * len(self.keys):
            self._resize()
        i = hash(key) % len(self.keys)
        first_deleted = None
        while self.keys[i] is not self.EMPTY:
            if self.keys[i] is self.DELETED:
                if first_deleted is None:
                    first_deleted = i
            elif self.keys[i] == key:
                self.vals[i] = value
                return
            i = (i + 1) % len(self.keys)
        if first_deleted is not None:
            i = first_deleted
        else:
            self.n += 1
        self.keys[i], self.vals[i] = key, value

    def get(self, key, default=None):
        i = hash(key) % len(self.keys)
        while self.keys[i] is not self.EMPTY:
            if self.keys[i] is not self.DELETED and self.keys[i] == key:
                return self.vals[i]
            i = (i + 1) % len(self.keys)
        return default

    def delete(self, key):
        i = hash(key) % len(self.keys)
        while self.keys[i] is not self.EMPTY:
            if self.keys[i] is not self.DELETED and self.keys[i] == key:
                self.keys[i] = self.DELETED   # tombstone, не EMPTY!
                self.vals[i] = None
                return True
            i = (i + 1) % len(self.keys)
        return False

    def _resize(self):
        old = list(zip(self.keys, self.vals))
        size = len(self.keys) * 2
        self.keys, self.vals, self.n = [self.EMPTY] * size, [None] * size, 0
        for k, v in old:
            if k is not self.EMPTY and k is not self.DELETED:
                self.put(k, v)
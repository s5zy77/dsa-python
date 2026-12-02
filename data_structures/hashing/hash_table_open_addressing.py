class OpenAddressingHashTable:
    def __init__(self, size=7, mode="linear"):
        self.size = size
        self.mode = mode
        self.keys = [None] * size
        self.DELETED = "<DELETED>"

    def _h1(self, key):
        return key % self.size

    def _h2(self, key):
        return 1 + (key % (self.size - 1))

    def _probe(self, key, i):
        if self.mode == "linear":
            return (self._h1(key) + i) % self.size
        if self.mode == "quadratic":
            return (self._h1(key) + i * i) % self.size
        return (self._h1(key) + i * self._h2(key)) % self.size

    def insert(self, key):
        for i in range(self.size):
            idx = self._probe(key, i)
            if self.keys[idx] is None or self.keys[idx] == self.DELETED or self.keys[idx] == key:
                self.keys[idx] = key
                return True
        print("Hash Table Full")
        return False

    def search(self, key):
        for i in range(self.size):
            idx = self._probe(key, i)
            if self.keys[idx] is None:
                return -1
            if self.keys[idx] == key:
                return idx
        return -1

    def delete(self, key):
        idx = self.search(key)
        if idx != -1:
            self.keys[idx] = self.DELETED
            return True
        return False


if __name__ == "__main__":
    for probe_mode in ["linear", "quadratic", "double"]:
        ht = OpenAddressingHashTable(7, mode=probe_mode)
        for k in [50, 700, 76, 85, 92]:
            ht.insert(k)
        print(f"{probe_mode.capitalize()} Probing Table:", ht.keys)
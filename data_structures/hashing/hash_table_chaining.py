class ChainingHashTable:
    def __init__(self, size=7):
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        return key % self.size

    def insert(self, key, value):
        idx = self._hash(key)
        for pair in self.table[idx]:
            if pair[0] == key:
                pair[1] = value
                return
        self.table[idx].append([key, value])

    def search(self, key):
        idx = self._hash(key)
        for k, v in self.table[idx]:
            if k == key:
                return v
        return None

    def delete(self, key):
        idx = self._hash(key)
        for i in range(len(self.table[idx])):
            if self.table[idx][i][0] == key:
                self.table[idx].pop(i)
                return True
        return False

    def display(self):
        for i in range(self.size):
            print(f"Bucket {i}: {self.table[i]}")


if __name__ == "__main__":
    ht = ChainingHashTable(5)
    for k in [10, 15, 20, 7, 12]:
        ht.insert(k, f"val_{k}")
    ht.display()
    print("Search 15:", ht.search(15))
    ht.delete(15)
    print("After deleting 15:")
    ht.display()
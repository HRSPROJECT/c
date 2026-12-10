class LinearProbingHashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [None] * size
        self.DELETED = "<DELETED>"

    def _hash_function(self, key):
        return key % self.size

    def insert(self, key):
        index = self._hash_function(key)
        original_index = index
        first_free = None
        while self.table[index] is not None:
            if self.table[index] == key:
                print(f"Key {key} already exists at index {index}.")
                return
            if self.table[index] == self.DELETED and first_free is None:
                first_free = index
            index = (index + 1) % self.size
            if index == original_index:
                break
        if first_free is None and self.table[index] is None:
            first_free = index
        if first_free is None:
            print("Hash table is full. Cannot insert.")
            return
        self.table[first_free] = key
        print(f"Inserted key {key} at index {first_free}.")

    def search(self, key, verbose=True):
        index = self._hash_function(key)
        original_index = index
        while self.table[index] is not None:
            if self.table[index] == key:
                if verbose:
                    print(f"Key {key} found at index {index}.")
                return index
            index = (index + 1) % self.size
            if index == original_index:
                break
        if verbose:
            print(f"Key {key} not found.")
        return None

    def delete(self, key):
        index = self.search(key, verbose=False)
        if index is None:
            print(f"Key {key} not found. Nothing to delete.")
            return
        self.table[index] = self.DELETED
        print(f"Key {key} deleted from index {index}.")

    def display(self):
        print("Hash Table:")
        for i, key in enumerate(self.table):
            print(f"Index {i}: {key}")

ht = LinearProbingHashTable()
ht.insert(10)
ht.insert(20)
ht.insert(30)
ht.insert(20)
ht.insert(15)
ht.insert(25)
ht.display()
print()
ht.search(20)
ht.search(99)
print()
ht.delete(20)
ht.search(20)
ht.search(30)
print()
ht.insert(40)
ht.display()

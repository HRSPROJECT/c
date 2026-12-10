class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash_function(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self._hash_function(key)
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                print(f"Key {key} updated with value '{value}' at index {index}.")
                return
        self.table[index].append([key, value])
        print(f"Inserted ({key}, '{value}') at index {index}.")

    def search(self, key):
        index = self._hash_function(key)
        for k, v in self.table[index]:
            if k == key:
                print(f"Key {key} found at index {index} with value '{v}'.")
                return v
        print(f"Key {key} not found.")
        return None

    def delete(self, key):
        index = self._hash_function(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                print(f"Key {key} deleted from index {index}.")
                return True
        print(f"Key {key} not found. Nothing to delete.")
        return False

    def display(self):
        print("Hash Table (Chaining):")
        for i, chain in enumerate(self.table):
            if chain:
                print(f"Index {i}: " + " -> ".join(f"({k}, '{v}')" for k, v in chain))
            else:
                print(f"Index {i}: empty")

ht = HashTable()
ht.insert(15, "Apple")
ht.insert(25, "Banana")
ht.insert(35, "Cherry")
ht.insert(7, "Mango")
ht.insert(12, "Grapes")
ht.insert(25, "Orange")
ht.display()
print()
ht.search(25)
ht.search(99)
print()
ht.delete(15)
ht.delete(99)
print()
ht.display()

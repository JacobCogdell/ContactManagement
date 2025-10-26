class Contact:


    def __init__(self, name: str, number: str):
        self.name = name
        self.number = number

    def __str__(self):
        return f"{self.name}: {self.number}"
    
class Node:
    def __init__(self, key: str, value: Contact):
        self.key = key
        self.value = value
        self.next = None

class HashTable:
    def __init__(self, size: int = 10):
        self.size = size
        self.table = [None] * self.size

    def hash_function(self, key: str) -> int:
        hash_total = 0
        for char in key:
            hash_total += ord(char)
        return hash_total % self.size
    

    def insert(self, key: str, value: str):
        # Create a new contact
        new_contact = Contact(key, value)

        # Compute the hash index
        index = self.hash_function(key)

        # Check for existing node at the index
        current_node = self.table[index]

        # No collision, insert directly
        if current_node is None:
            self.table[index] = Node(key, new_contact)
            return
        
        # Collision occurred, handle with chaining
        while current_node:
            if current_node.key == key:
                # Update existing contact
                current_node.value = new_contact
                return
            if current_node.next is None:
                break
            current_node = current_node.next

        # Append new node at the end of the chain
        current_node.next = Node(key, new_contact)
        

    def search(self, key: str) -> Contact:
        # Compute the hash index
        index = self.hash_function(key)
        current = self.table[index]

        while current:
            if current.key == key:
                return current.value
            current = current.next
        # Not found
        return None

    def print_table(self):
        for i, node in enumerate(self.table):
            if node:
                print(f"Index {i}: ", end="")
                current = node
                while current:
                    print(f" -> {current.value}", end=" ")
                    current = current.next
                print()       
            else:
                print(f"Index {i}: Empty")

# Test your hash table implementation here.
print("Test 1: Empty Table")
test_table = HashTable(10)
test_table.print_table()

print("\nTest 2: Family Table")
fam_table = HashTable(10)
fam_table.insert("Jacob", "111-111-8672")
fam_table.insert("Greg","111-111-1179")
fam_table.insert("Jennifer","111-111-1701")
fam_table.print_table()

print("\nTest 3: Search Test")
contact = fam_table.search("Greg")
print("Search result:", contact) 

print("\nTest 4: Collision Test")
coll_table = HashTable(10)
coll_table.insert("Amy", "111-111-2222")
coll_table.insert("May", "222-222-3333")
coll_table.insert("Alex", "333-333-4444")
coll_table.insert("Lexa", "444-444-5555")
coll_table.insert("Axel", "555-555-6666")
coll_table.print_table()

print("\nTest 5: Duplicate Test")
coll_table.insert("Alex", "999-999-9999")  # Should update Rebecca's number
coll_table.print_table()

print("\nTest 6: Search for a Missing Value")
print(coll_table.search("NotHere"))
class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self._size += 1

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next_node
        return result

    def count_elements(self):
        return self._size

    def remove_from_beginning(self):
        if self.head is None:
            return None
        value = self.head.value
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value
    def remove_from_end(self):
        if self.head is None:
            return None
        value = self.tail.value
        if self.head is self.tail:
            self.head = None
            self.tail = None
        else:
            current = self.head
            while current.next_node is not self.tail:
                current = current.next_node
            self.tail = current
            self.tail.next_node = None
        self._size -= 1
        return value

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next_node
        return None

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        current = self.head
        while current.next_node is not None:
            if current.next_node.value == value:
                removed = current.next_node
                current.next_node = current.next_node.next_node
                if removed is self.tail:
                    self.tail = current
                self._size -= 1
                return value
            current = current.next_node
        return None

    def display(self):
        values = self.to_list()
        if not values:
            print("Lista jest pusta")
        else:
            print(" -> ".join(map(str, values)))

class DoublyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.head = new_node
        self._size += 1
    def to_list_reverse(self):
        result = []
        current = self.tail
        while current is not None:
            result.append(current.value)
            current = current.previous_node
        return result
    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        value = super().remove_from_beginning()   # robi całą starą robotę
        if self.head is not None:                                    # luka 1: kiedy jest sens ruszać head?
            self.head.previous_node = None                                    # luka 2: co zrobić z previous_node nowego head?
        return value

    def remove_value(self, value):
        node = self.find(value)
        if node is None:
            return None
        if node is self.head:
            return self.remove_from_beginning()
        if node is self.tail:
            return self.remove_from_end()
        lewy = node.previous_node
        prawy = node.next_node
        prawy.previous_node = lewy
        lewy.next_node = prawy
        self._size -= 1
        return value
d = DoublyLinkedList()
for x in (4, 9, 2):
    d.add_at_end(x)
print(d.remove_value(9))   # 9
print(d.to_list())         # powinno być [4, 2]
print(d.count_elements())  # 2
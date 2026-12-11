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
        value = super().remove_from_beginning()
        if self.head is not None:
            self.head.previous_node = None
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

class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head
    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head
    def to_list(self):
        result = []
        current = self.head
        for i in range(self._size):
            result.append(current.value)
            current = current.next_node
        return result
    def find(self, value):
        current = self.head
        for i in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def remove_from_beginning(self):
        if self.head is None:
            return None
        self.tail.next_node = None
        value = super().remove_from_beginning()
        if self.head is not None:
            self.tail.next_node = self.head
        return value

    def remove_from_end(self):
        if self.head is None:
            return None
        self.tail.next_node = None
        value = super().remove_from_end()
        if self.head is not None:
            self.tail.next_node = self.head
        return value

    def remove_value(self, value):
        if self.head is None:
            return None
        self.tail.next_node = None
        result = super().remove_value(value)
        if self.head is not None:
            self.tail.next_node = self.head
        return result
class CircularDoublyLinkedList(DoublyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail

    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail

    def to_list_reverse(self):
        result = []
        current = self.tail
        for i in range(self._size):
            result.append(current.value)
            current = current.previous_node
        return result
    def to_list(self):
        result = []
        current = self.head
        for i in range(self._size):
            result.append(current.value)
            current = current.next_node
        return result
    def find(self, value):
        current = self.head
        for i in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def remove_from_beginning(self):
        if self.head is None:
            return None
        self.tail.next_node = None
        self.head.previous_node = None
        value = super().remove_from_beginning()
        if self.head is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return value

    def remove_from_end(self):
        if self.head is None:
            return None
        self.tail.next_node = None
        self.head.previous_node = None
        value = super().remove_from_end()
        if self.head is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return value

class Queue:
    def __init__(self):
        self._list = SinglyLinkedList()

    def enqueue(self, value):
        self._list.add_at_end(value)

    def dequeue(self):
        return self._list.remove_from_beginning()

    def is_empty(self):
        return self._list.head is None

    def size(self):
        return self._list.count_elements()

    def to_list(self):
        return self._list.to_list()

    def peek(self):
        if self._list.head is None:
            return None
        return self._list.head.value

class Stack:
    def __init__(self):
        self._list = SinglyLinkedList()

    def push(self, value):
        self._list.add_at_beginning(value)

    def pop(self):
        return self._list.remove_from_beginning()

    def is_empty(self):
        return self._list.head is None

    def size(self):
        return self._list.count_elements()

    def to_list(self):
        return self._list.to_list()

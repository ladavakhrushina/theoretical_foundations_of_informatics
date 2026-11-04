class Node:

    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, value):
        """добавляет значение в конец списка"""
        node = Node(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, request_id):
        """ищет заявку по номеру"""
        def search(node):
            if node is None:
                return None
            if node.value.get("номер") == request_id:
                return node.value
            return search(node.next)
        return search(self.head)

    def to_list(self):
        """возвращает значения"""
        def collect(node):
            if node is None:
                return []
            return [node.value] + collect(node.next)
        return collect(self.head)

    def reverse(self):
        """разворачивает список"""
        previous = None
        current = self.head
        self.tail = self.head
        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        self.head = previous

    def __len__(self):
        return self.size

    def __repr__(self):
        return f"LinkedList({self.to_list()!r})"


class Queue:

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, value):
        """добавляет элемент в хвост"""
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def dequeue(self):
        """извлекает первый элемент"""
        if self.head is None:
            raise IndexError('извлечение из пустой очереди')
        value = self.head.value
        self.head = self.head.next
        self.size -= 1
        if self.head is None:
            self.tail = None
        return value

    def remove_value(self, request_id):
        """удаляет из очереди заявку с указанным номером"""
        previous = None
        current = self.head
        while current is not None:
            if current.value.get("номер") == request_id:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                self.size -= 1
                return True
            previous, current = current, current.next
        return False

    def to_list(self):
        """возвращает копию значений очереди"""
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def __len__(self):
        return self.size

    def __repr__(self):
        return f"Queue({self.to_list()!r})"


class Stack:

    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, value):
        """добавляет значение на вершину стека"""
        node = Node(value)
        node.next = self.top
        self.top = node
        self.size += 1

    def pop(self):
        """снимает вершину стека"""
        if self.top is None:
            raise IndexError('извлечение из пустого стека')
        value = self.top.value
        self.top = self.top.next
        self.size -= 1
        return value

    def __len__(self):
        return self.size

    def __repr__(self):
        values = []
        current = self.top
        while current is not None:
            values.append(current.value)
            current = current.next
        return f"Stack({values!r})"


class HashTable:

    def __init__(self):
        self.data = {}

    def set(self, key, value):
        """сохраняет значение по ключу"""
        if type(key) not in (int, str, tuple, frozenset):
            raise TypeError("ключ должен быть неизменяемым")
        self.data[key] = value

    def get(self, key, default = None):
        """возвращает занчение по ключу"""
        return self.data.get(key, default)

    def contain(self, key):
        return key in self.data

    def __len__(self):
        return len(self.data)

    def values(self):
        """возвращает значения"""
        return list(self.data.values())

    def __repr__(self):
        return f"HashTable({self.data!r})"
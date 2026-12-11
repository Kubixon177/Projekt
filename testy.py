from Projekt import (
    SinglyLinkedList,
    CircularSinglyLinkedList,
    Queue,
    Stack,
)

#1
lista, q, s = SinglyLinkedList(), Queue(), Stack()
pusta = (lista.remove_from_beginning(), lista.find(4), q.dequeue(), s.pop())
print(f"1. Pusta struktura:   {pusta}")

#2
lista.add_at_beginning(10)
lista.remove_from_beginning()
lista.add_at_end(20)
lista.remove_from_end()
print(f"2. Jeden węzeł:       head={lista.head}, tail={lista.tail}")

#3
lista = SinglyLinkedList()
for i in [4, 9, 2]:
    lista.add_at_end(i)
print(f"3. Kilka elementów:   {lista.to_list()}")

#4
lista = SinglyLinkedList()
for i in [4, 9, 4, 2]:
    lista.add_at_end(i)
print(f"4. Przed usunieciem duplikatu: {lista.to_list()}")
szukana = 4
pierwszy = lista.find(4) is lista.head
lista.remove_value(4)
print(f"4. Duplikaty:         szukany_duplikat= {szukana} pierwszy_węzeł={pierwszy}, wynik={lista.to_list()}")

#5
cykliczna = CircularSinglyLinkedList()
for i in [4, 9, 2]:
    cykliczna.add_at_end(i)
print(f"5. Cykle:             szukamy_99={cykliczna.find(99)}, lista={cykliczna.to_list()}")

#6
q = Queue()
for i in [4, 9, 2]:
    q.enqueue(i)
print(f"6. Kolejka FIFO:      {[q.dequeue() for i in range(4)]}")

#7
s = Stack()
for i in [4, 9, 2]:
    s.push(i)
print(f"7. Stos LIFO:         {[s.pop() for i in range(4)]}")
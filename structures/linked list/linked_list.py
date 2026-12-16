class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    # Добавление в начало - O(1)
    def prepend(self, val):
        # new_node -> объект узла с нашим значением
        new_node = Node(val)
        # переменная next ссылается на голову
        new_node.next = self.head
        # голова = добавленный элемент
        self.head = new_node

    # Добавление в конец - O(n)
    def append(self, val):
        # new_node -> объект узла
        new_node = Node(val)
        # если нет головы (список пуст)
        if not self.head:
            # новый узел становится головой списка
            self.head = new_node
            return

        # ставим бегунок curr на самое начало (первый узел списка)
        curr = self.head
        # цикл по curr.next
        while curr.next:
            curr = curr.next    # идем до последнего узла
        # тк идем до последнего -> наше число в конце
        # цикл остановился на последнем узле.
        curr.next = new_node

    # Удаление первого узла с нужным значением - O(n)
    def delete(self, val):
        # если список пуст (нет головы)
        # Останавливаем функцию
        if not self.head:
            return

        # Если удаляем голову списка
        if self.head.val == val:
            # голова = след.значение
            self.head = self.head.next
            return
        
        # бегунок на начало
        curr = self.head
        # цикл по всем эл
        while curr.next:
            # если след элемент == элементу который хотим удалить
            if curr.next.val == val:
                curr.next = curr.next.next # перепрыгиваем удаляемый узел
                return
            # бегунок на след элемент
            curr = curr.next

    
    # Красивый вывод через print()
    def __str__(self):
        values = []
        curr = self.head
        while curr:
            values.append(str(curr.val))
            curr = curr.next
        return " -> ".join(values) + " -> None"

    
if __name__ == '__main__':
    ll = LinkedList()
    ll.append(10)
    ll.append(20)
    ll.append(5)
    print(ll) # 5 -> 10 -> 20 -> None

    ll.delete(10)
    print(ll) # 5 -> 20 -> None
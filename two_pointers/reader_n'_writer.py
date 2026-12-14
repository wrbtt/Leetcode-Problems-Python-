
#! 1. 283. Move Zeroes (easy)
# Дан массив целочисленных значений nums 
# переместите все 0 в его конец, сохранив относительный
# порядок ненулевых элементов.

# Обратите внимание, что это нужно сделать 
# не создавая копию массива.

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify
        nums in-place instead.
        """

        # Нужно переместить все 0 в конец, сохранив
        # существующий порядок.
        # Идея: Two Pointers: Reader & writer
        #  time: O(n), space: O(1).
        # инициализируем writer=0
        # идем reader'ом по диапазону размера массива
        #    сравниваем в цикле текущ.значение по индексу
        #     reader, если reader != 0:
        #         меняем местами reader(ненулевое) с нулевым знач.
        #         инкрементируем writer += 1
        #
        # таким образом каждая итерация применяется к измененному
        #   in-place массиву, так, что нули меняются местами с 
        #   числами>0
        #! Пока writer == reader -> nums[writer] не ноль.
        #! как только writer < reader -> nums[writer] всегда ноль.

        writer = 0
        for reader in range(len(nums)):
            if nums[reader] != 0:
                nums[writer], nums[reader] = nums[reader], nums[writer]
                writer += 1

        # Исходный массив: nums=[0, 1, 0, 3, 12]
        #
        # 1 итерация: reader=0, nums[reader]=0
        #       0 != 0: False, скипаем
        #       writer=0
        #       nums=[0, 1, 0, 3, 12] (Исходный)
        #
        # 2 итерация: reader=1, nums[reader]=1
        #       1 != 0: True, меняем + инкрементируем writer
        #    nums[writer]=0, nums[reader]=1 -> меняем местами:
        #       nums=[1, 0, 0, 3, 12] 
        #       writer = 1
        #
        # 3 итерация: reader=2, nums[reader]=0
        #    0 != 0: False, скипаем
        #    writer=1
        #    nums=[1, 0, 0, 3, 12] (Что и на 2 итерации тк не меняли)
        #
        # 4 итерация: reader=3, nums[reader]=3
        #    3 != 0: True, меняем, writer += 1
        #    nums[writer]=0, nums[reader]=3 -> меняем: 
        #       nums=[1, 3, 0, 0, 12]
        #       writer=2
        #
        # 5 итерация: reader=4, nums[reader]=12
        #    12 != 0: True, меняем
        #    nums[writer]=0, nums[reader]=12
        #       nums[1, 3, 12, 0, 0]
        #       writer=3
        # КОНЕЦ ЦИКЛА 

    
if __name__ == '__main__':
    solution = Solution()
    print (
        solution.moveZeroes([0, 1, 0, 3, 12])
        # [1, 3, 12, 0, 0]
    )


#! свойства: 
#! writer == reader -> nums[writer] != 0
#! writer < reader -> nums[writer] == 0
#   позволяют сделать практическую оптимизацию операций записи в
#   память #!(убрать лишние обмены)

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:

        # Идея: 
        #  reader итерируется по диапазону размера массива
        #  с каждой итерацией он +1
        #  У нас имеются 2-е ситуации:
        #
        #!      1. Указатели идут вместе (нулей еще не встречали):
        #! если writer == reader => смотрим на nums[reader]:
        #       nums=[14, 0, 7, 42, 0, 5, 0]
        # writer=0, nums[writer]=14
        # reader=0, nums[reader]=14
        #     nums[reader](14) != 0: True
        #     writer == reader => менять не с кем (число уже на своем месте)
        #     оба идут дальше: writer += 1 (writer=1), reader -> 1
        #  
        #!      2. reader ушел вперед, а writer застрял на первом нуле:
        #! если writer < reader => nums[writer] ГАРАНТИРОВАННО 0!
        #
        # Допустим 2-я итерация (момент разделения):
        # writer=1, reader=1, nums=[14, 0, 7, 42, 0, 5, 0]
        #     nums[reader](0) != 0: False
        #     writer стоит на месте (writer=1), а reader уходит вперед (reader=2)
        #
        # 3-я итерация (теперь writer < reader):
        # writer=1, nums[writer]=0
        # reader=2, nums[reader]=7
        #     nums[reader](7) != 0: True
        #     writer(1) < reader(2): True => затираем ноль:
        #       nums[writer] = nums[reader] (nums[1] = 7)
        #       nums[reader] = 0            (nums[2] = 0)
        #! [14, 7, 0, 42, 0, 5, 0]
        #     writer += 1 (writer=2)



        #! Второй трейсер для наглядности.
        # nums=[0, 1, 0, 3, 12]
        #  
        # writer = 0
        # 1 итерация: reader=0, nums[reader]=0
        #     nums[reader] != 0: False
        #! [0, 1, 0, 3, 12]
        #
        # writer = 0
        # 2 итерация: reader=1, nums[reader]=1
        #     nums[reader] != 0: True
        #         writer(0) < reader(1): True
        #            nums[writer] = nums[reader]
        #![1, 0, 0, 3, 12] 0 свапнулось с 1 местами          
        #           writer += 1
        #   
        # writer = 1
        # 3 итерация: reader=2, nums[reader]=0
        #       nums[reader](0) != 0: False
        #![1, 0, 0, 3, 12] 
        #
        # writer = 1 
        # 4 итерация: reader=3, nums[reader]=3
        #      nums[reader](3) != 0: True
        #         writer(1) < reader(3): True
        #![1, 3, 0, 0, 12] # 0 свапнулось с 3 местами
        #          writer += 1
        #
        # writer = 2
        # 5 итерация: reader=4, nums[reader]=12
        #    nums[reader](4) != 0: True
        #       writer(2) < reader(4): True
        #![1, 3, 12, 0, 0] # 0 свапнулось с 12 местами
        #      writer += 1
        # КОНЕЦ 

        #! суть оптимизации: Если в массиве вообще нет 0
        # [1, 2, 3, 4], код сделает 0 операций 
        # Best case: O(1)
        #! Вместо 3 внутр.операций при каждом обмене
        #   (чтение, временная переменная, две записи)
        # делается всего 2 прямых присваивания.
        writer = 0
        for reader in range(len(nums)):
            if nums[reader] != 0:
                if writer < reader:
                    nums[writer] = nums[reader]
                    nums[reader] = 0
                writer += 1


#! РЕШИТЬ 

#! 26. Remove Duplicates from Sorted Array (easy)

# Дан массив целочисленных значений nums, отсортированный в 
# неубывающем порядке, удалите дубликаты на месте так, чтобы 
# каждый уникальный элемент появлялся только один раз.
# Порядок элементов должен оставаться тем же. Верните 
# количество уникальных элементов в nums

# Предположим, что k - это количество уникальныъ элементов в 
# nums. Чтобы решение прошло все тесты, нужно выполнить 
# следующие действия:

# - Изменить массив nums так, чтобы первые k элементов nums
# содержали уникальные элементы в том же порядке, в каком они были
# изначально в массиве nums.

# - Вернуть значение k.

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        # Задача: удалить дубликаты сохраняя при этом порядок
        # и вернуть значение k (кол-во уникальных элементов (размер))


        #! Идея: тк первый элемент всегда уникальный:
        #! начинаем с индекса 1: writer=1
        #! в цикле for reader in range(1, len(nums)):
        # !    опять же, начали с 1 тк первый всегда уникальный
        #!   сравниваем текущ.элемент с следующим:
        #!   если нашли новый элемент(nums[reader]) который
        #! отличается от предыдущего уникального:
        #!    nums[reader] != nums[writer - 1]
        #! записываем в nums[writer]
        #! икнрементируем writer += 1. для сравнения след.элемента
        #!
        #! возвращаем writer, тк он инкрементируется в момент
        #! нахождения уникального значения.

        writer = 1
        for reader in range(1, len(nums)):
            if nums[reader] != nums[writer]:
                nums[writer] = nums[reader]
                writer += 1

        return writer



#! 27. Sort Colors (medium)

# Дан массив nums с n объектами, окрашенными в красный, белый
# и синий цвета, отсортируйте их на месте так, чтобы объекты одного
# цвета были соседними, и цвета следовали в следующем порядке:
#     красный -> белый -> синий.

# Будем использовать целые числа 0, 1 и 2 для обозначения красного
# белого и синего цветов соответственно.

# Вы должны решить эту задачу без использования встроенной функции
# сортировки

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        #!Задача:  Отсортировать in-place, 
        #! так, чтобы цвета одного цвета - соседними
        #! в порядке: красный -> белый -> синий.

        #! Идея: использовать Dutch National Flag Problem
        #
        # разделим элементы на 3 секции
        # - все что слева -> low (0)
        # - середина -> mid (1)
        # - все что справа -> high (2)

        # сравниваем значение в середине:
        # если середина == 0: меняем местами середину с лоу
        #   двигаем середину и лоу вперед на 1
        # иначе если середина == 1: просто двигаем середину
        # иначе (середина == 2): меняем местами середину с хай
        #   двигаем хай назад.

        low = 0
        mid = 0
        high = len(nums) - 1

        #! работает пока mid <= high:
        #! mid а не low, тк mid -> это наш бегунок, который 
        #! проверяет элементы. mid указывает на первый
        #! еще не проверенный элемент
        while mid <= high:
            if nums[mid] == 0:
                nums[mid], nums[low] = nums[low], nums[mid]
                mid += 1
                low += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1
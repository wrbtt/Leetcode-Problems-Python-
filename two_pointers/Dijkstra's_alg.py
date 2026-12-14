

#! Time complexity: O(n)
#! Space complexity: O(1)

# low=0 -> граница для нулей (все, что левее low, уже точно 0)
# mid=0 -> текущий проверяемый элемент (читатель)
# high = len(nums) - 1 -> граница для двоек (все, что правее high,
# уже точно 2).

# Цикл идет, пока mid <= high:
#
# - Если nums[mid] == 0: меняем местами nums[low] и nums[mid].
#  Теперь 0 на своем месте слева, поэтому двигаем оба указателя:
#       low += 1 и mid += 1.

# - Если nums[mid] == 1: единица и так должна быть посередине,
#   просто двигаем: mid += 1

# - Если nums[mid] == 2: меняем местами nums[mid] и nums[high].
#   Теперь 2 на своем месте справа, поэтому двигаем high -= 1.
#   Важно: mid здесь не двигаем, потому что с правого края (high)
#   мог прилететь еще не проверенный 0 или 2, который нужно проверить
#   на следующей итерации!


def sortColors(self, nums: list[int]) -> None:
    low = 0 # все что слева (0)
    mid = 0 # середина (1)
    high = len(nums) - 1 # все что спрва (2)

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else: # nums[mid] == 2
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
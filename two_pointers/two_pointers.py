
#! Встречные укзаатели (Opposite Direction)
# time: O(n), space: O(1)

# Отсортированные массивы, поиск пар,
# проверка на палиндром, разворот массива

# Two Sum II, Valid Palindrome, COntainer With Most Water

def two_sum_sorted(nums: list[int], target: int) -> list[int]:

    left, right = 0, len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]

        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return []


#! Однонаправленные: Быстрый и Медленный (Fast & Slow)

# time: O(n), space: O(1)

# Linked Lists и циклические последовательности
# Linked List Cycle, Middle of the Limked Listm Happy Number.

def has_cycle(head) -> bool:
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False


#! Reader & Writer, In-place
# time: O(n), space: O(1)

# Изменение массива на месте без выделения доп памяти.
# Remove Duplicate from Sorted Array, Move Zeroes, Remove
# Element.

def move_zeroes(nums: list[int]) -> None:
    writer = 0

    for reader in range(len(nums)):
        if nums[reader] != 0:
            nums[writer], nums[reader] = nums[reader], nums[writer]
            writer += 1


#! Sliding Window
# time: O(n), space: O(k), где k размер алфавита

# Поиск оптимального(самого длинного, короткого или с нужной
# суммой) непрерывного подмассива или подстроки.

# Longest Substring Without Repeating Characters, Minimum Size
#  Subarray Sum.

def length_of_longest_substring(s: str) -> int:
    seen = set()
    left = 0
    max_len = 0 

    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_len = max(max_len, right-left+1)

    return max_len



#! Два указаетеля на 2х разных массивах (Two Arrays)
# time: O(n + m), где n, m - длины строк.
# space: O(1)

# Слияние, сравнение или поиск пересечений 2х отсортированных 
# массивов или строк
# Merge Sorted Array, Intersection of Two Arrays II, 
# Is Subsequence.


def is_subsequence(s: str, t: str) -> bool:
    i, j = 0, 0

    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            i += 1  # нашли совпадение ищем следующий символ s
        j += 1      # по строке t идем вперед всегда
    return i == len(s) 
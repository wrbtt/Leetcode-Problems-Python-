
#! 07.11.26 

# 125. Valid Palindrome
class Solution:
    def isPalindrome(self, s: str) -> bool:

        # Opposite Direction
        # ставим 2 указателя на начало и конец
        # сравниваем их если значения по указателям равны
        # True - это палиндром, иначе False - нет
        # с каждой итерацией двигаем указатели независимо от условий
        # просто друг к другу
        #! нужно удалить все не буквенно-цифровые символы
        #! привести все к нижнему регистру
        #! если символ не буквенно-цифровый - пропускаем его
        # условная запятая может встретиться с 2х сторон
        # смотря какой указатель быстрее на нее наткнется

        left, right = 0, len(s) - 1
        while right < left:

            if not s[left].isalnum():
                left += 1
                continue #! чтобы не скипнуть еще один пробел

            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True

if __name__ == '__main__':
    solution = Solution()
    print(
        solution.isPalindrome('A man, a plan, a canal: Panama')
    )




# 167. Two Sum
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        # Opposite Direction: 2 указателя на начало и конец
        # считаем сумму в цикле 
        # if current_sum == target: возвращаем индексы 
        # elif current_sum < target: двигаем лефт
        # else current_sum > target: двигаем райт

        left, right = 0, len(numbers) - 1
        while left < right:
            current_sum = numbers[left] + numbers[right]

            if current_sum == target:
                return [left+1, right+1] # массив с 1 
            elif current_sum < target:
                left += 1
            else:
                right -= 1


if __name__ == '__main__':
    solution = Solution()
    print (
        solution.twoSum([2, 7, 11, 15], 9)
    ) # [1, 2]




# 11. Container With Most Water
class Solution:
    def maxArea(self, height: list[int]) -> int:

        # Нужно найти максимальную площадь
        # Что мы знаем:
        # 1. вода выливается через край (самый большой)
        #   => значит высота всего контейнера - минимальная сторона
        # 2. ширина контейнера - это разница от расстояния
        #   точки на X оси это индексы => ширина = индекс1 - индекс2
        # 3. площадь = высота * ширину
        #! ВАЖНО: при поиске минимального значения
        #! сдвигаем указатель минимального тк мы уже
        #! нашли ее наилучший возможный результат,
        #! и оставлять его нет никакого смысла - идем к следующему

        left, right = 0, len(height) - 1
        max_area = 0
        while left < right:
            distance = right - left 

            if height[left] > height[right]:
                min_val = height[right]
                right -= 1
            else:
                min_val = height[left]
                left += 1

            area = distance * min_val
            if area > max_area:
                max_area = area

        return max_area



# 15. 3Sum
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        # внешний цикл для k-индекса
        # сложность всего алгоритма: O(n^2)
        # во внешнем инициализируем left, right
        #   и с каждой итерацией обновляем

        # 1. Сортируем массив тк без сортировки не сработают
        # встречные указатели (left, right)
        #   и одинаковые числа встанут рядом друг с другом, и
        #   нам будет легко их пропускать, чтобы не собрать дубликаты
        #   троек
        # 
        # 2. Фиксируем первое число:
        #       идем циклом for i in range(len(nums)): ...
        #   - Защита от дубликатов №1: если текущее число такое же
        #   как и предыдущее (i > 0 and nums[i] == nums[i-1]),
        #   просто пропускаем его (continue) - мы уже собрали все тройки
        #   с этим числом на сортировке (шаг №1)
        #
        # 3. Ищем оставшиеся два числа указателями 
        # (left = i + 1, right = len(nums) - 1)
        #   - Считаем сумму total = nums[i] + nums[left] + nums[right]
        #   - if total < 0 -> сумма маленькая -> left += 1
        #   - if total > 0 -> сумма большая -> двигаем right -= 1.
        #
        #  4. Когда нашли тройку (total == 0):
        #   - Добавляем [nums[i], nums[left], nums[right]] в ответ
        #   - Сдвигаем оба указателя (left += 1, right -= 1)
        #   - Защита от дубликатов №2: если новый nums[left] равен
        #   - предыдущему: 
        #   (while left < right and nums[left] == nums[left - 1]:
        #       left += 1), проскакиваем одинаковые числа слева,
        #   чтобы не записать ту же тройку второй раз.

        #! Достаточно двигать только left (а не right)
        #! Как только while left < right and nums[left] == nums[left-1]:
        #! перешагнет все одинаковые нули и встанет на новое число
        # (например, 1 или 2), сумма nums[i] + nums[left] + nums[right]
        #   гарантировано станет больше нуля, и алгоритм сам собой
        # сдвинет right через ветку: #! elif total > 0: right -=1
        #
        #! => У нас нарушиться комбинация: если поменять хоть одно 
        #! число ТО тройка уже станет уникальной 
        #! И ИМЕННО ПОЭТОМУ НАМ ДОСТАТОЧНО ДВИГАТЬ ТОЛЬКО 
        #! left, а не right.


        n = len(nums)
        nums.sort()
        res = []
        for i in range(n):
            #! защита от дубликатов
            if i > 0 and nums[i] == nums[i-1]:
                continue # пропускаем если дубликат
                
            left, right = i+1, n-1
            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else: # total == 0
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left-1]:
                        left += 1

        return res


if __name__ == '__main__':
    solution = Solution()
    print(
        solution.threeSum([-1, 0, 1, 2, -1, -4])
    ) # [[-1, -1, 2], [-1, 0, 1]]

    print (
        solution.threeSum([0, 1, 1])
    )

    print (
        solution.threeSum([0, 0, 0])
    )
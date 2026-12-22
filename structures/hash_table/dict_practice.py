

#! 1. Рекурсивное "уплощение" вложенного словаря (Flatten dict)

# Преобразовать в плоский словарь, склеивая ключи через
# точку 
# Ожидаемый результат:
#   {'user.id': 42, 'user.profile.name': 'Alex', 
#   'user.profile.role': 'dev', 'active': True
#   }

#! .append() кладет объект целиком
#! .extend() "распаковывает" коллекцию и добавляет каждый ее элемент по отдельности.


a = [1, 2]
a.append([3, 4])
print(a) # [1, 2, [3, 4]] # - список добавился целиком (длина 3)

b = [1, 2]
b.extend([3, 4])
print(b) # [1, 2, 3, 4] - элементы влились в общий список (длина 4)



nasted = {
    'user': {
        'id': 42,
        'profile': {'name': 'Alex', 'role': 'dev'}
    },
    'active': True
}

def flatten_dict(d: dict,  parent_key: str = '', sep: str = '.') -> dict:
    items = []
    for k, v in d.items():
        #! Если parrent_key уже есть (мы внутри влож.словаря), он склеивается
        #! с текущим ключом k через точку ("user.id")
        #! Если parrent_key пустой (мы на самом верхнем уровне), берется просто ключ k
        # ("user")
        new_key = f"{parent_key}{sep}{k}" if parent_key else str(k)

        # Если значение словарь И он не пуст.
        if isinstance(v, dict) and v:
            # в items добавляется рез рекурсии в которую передан new_key как новый
            # parent_key.
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else: # если нет (это число, строка, булево знач или все что угодно)
            # мы дошли до конца ветки. Пара (new_key, v) сохраняется в список items 
            # через .append()
            items.append((new_key, v))

    return dict(items)

# if __name__ == '__main__':
#     print(flatten_dict(nasted))



#! 2. Обратная операция "Разворачивание" плоского словаря (Unflatten dict)
#!     Превратить плоский словарь с составными ключами обратно во вложенный

flat = {
    'user.id': 42,
    'user.profile.name': 'Alex',
    'user.profile.role': 'dev',
    'active': True
}

# Ожидаемый результат:
# {'user': {'id': 42, 'profile': {'name': 'Alex', 'role': 'dev'}}, 'active': True}

def unflatten_dict(d: dict, sep: str = '.') -> dict:
    nested = {}

    for k, v in flat.items():
        parts = k.split('.') #! Разбиваем ключ на части: ['user', 'profile', 'name']
        current = nested  #! начинаем с корня нового словаря

        #! current = nested; current ссылается на тот же объект в памяти что и nested.
        # в данном случае на словарь. Грубо говоря current и nested указатели.

        #! В Python переменные не образуют "цепочек" друг за другом. Когда выполняется строчка
        # current = nested, Python копирует адрес в памяти который записан в nested, и копирует
        # этот адрес прямо в current: 

        # - nasted -> {словарь}
        # - current -> {словарь}

        for part in parts[:-1]: #! Идем по всем частям, кроме последней
            current = current.setdefault(part, {}) # Создаем вложенный словарь, если его нет 
            # и заходим внутрь

        current[parts[-1]] = v # Записываем само значение по последнему ключу. 

    return nested #! Возвращаем nested, тк nested и current ссылаются на один и тот же словарь
    #! в памяти, но current в процессе работы убегает вглубь, а nested остается на самом верхнем
    #! уровне

# if __name__ == '__main__':
#     print(unflatten_dict(flat))



#! 3. Дан список слов. Нужно собрать словарь, где ключ - первая буква слова,
#! а значение - список всех слов на эту букву. 

# Ожидаемый результат:
# {
# 'a': ['apple', 'apricot'],
#  'b': ['banana', 'blueberry'],
#  'c': ['cherry']
#  }

words = ['apple', 'banana', 'apricot', 'blueberry', 'cherry']

def group_by_first_letter(words: list[str]) -> dict[str, list[str]]:

    if not isinstance(words, list):
        raise TypeError('')
    if not words:
        raise ValueError('')

    res = {}
    for word in words:
        if not word: # Защита от пустых строк '' в списке
            datainue
        first_letter = word[0]
        #! если ключа нет - создаст пустой список, затем добавит туда слово
        res.setdefault(first_letter, []).append(word)

    return res


# if __name__ == '__main__':
#     print(group_by_first_letter(words))


#! Можно решить при помощи генератора списка. НО это будет медленнее
#! на больших списках (из-за вложенного прохода)

def group_by_fl(words: list[str]) -> dict[str, list[str]]:
    if not isinstance(words, list):
        raise TypeError('')
    if not words:
        raise ValueError('')

    # Собираем уникальные первые буквы dict.fromkeys сохраняет порядок
    #! fromkeys создает словарь с ключами и значением (по умолчанию None)
    keys = dict.fromkeys(w[0] for w in words if w)
    #! startwith() проверяет, начинается ли строка с указанного префикса, возвращает
    # True/False
    return {k: [w for w in words if w.startswith(k)] for k in keys}




#! 4. Группировка чисел по четности.
# Дан список целых чисел. Нужно собрать словарь с двумя ключами: 'even' (четные) и 
# 'odd' (нечетные), где значениями будут списки соответствующих чисел.

# Ожидаемый результат:
# {
#   'even': [2, 4, 6, 8, 10]
#   'odd': [1, 3, 5, 7, 9]
#  }

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def split_nums(nums: list[int]) -> dict[str, list[int]]:
    if not isinstance(nums, list):
        raise TypeError('')
    if not nums:
        raise ValueError('')

    res = {}
    for num in nums:
        if num % 2 != 0:
            res.setdefault('odd', []).append(num)
        else:
            res.setdefault('even', []).append(num)

    return res

# if __name__ == '__main__':
#     print(split_nums(numbers))


#! Поскольку ключей 2 и они известны заранее, можно сразу создать словарь
#! с пустыми списками и выбирать ключ в одну строку через тернарный оператор:


def group(nums: list[int]) -> dict[str, list[int]]:
    if not isinstance(nums, list):
        raise TypeError('')
    if not nums:
        raise ValueError('')

    res = {'even': [], 'odd': []}
    for num in nums:
        key = 'even' if num % 2 == 0 else 'odd'
        res[key].append(num)
    return res

# if __name__ == '__main__':
#     print(group(numbers))

#! Через генераторы списка. НО этот способ идеально подходит только тогда, когда ключей
#! мало (2-3 штуки)

def group_with_gen(nums: list[int]) -> dict[str, list[int]]:
    if not isinstance(nums, list):
        raise TypeError('')
    if not nums:
        raise ValueError('')

    res = {
        'even': [num for num in nums if num % 2 == 0],
        'odd': [num for num in nums if num % 2 != 0]
    }

    return res


#! 5. Инвертирование словаря (ключи <-> значения)
# Дан словарь, где ключи - имена сотрудников, а значения - названия их отделов.
# Нужно собрать новый словарь, где ключами станут отделы, а значениями - списки всех сотрудников
# из этого отдела 

# Ожидаемый результат:
# {
#   'IT': ['Анна', 'Виктор'],
#   'Маркетинг': ['Борис', 'Дмитрий'],
#   'Продажи': ['Галина']
#   }

employees = {
    'Анна': 'IT',
    'Борис': 'Маркетинг',
    'Виктор': 'IT',
    'Галина': 'Продажи',
    'Дмитрий': 'Маркетинг'
}

def employees_dict(emp: dict[str]) -> dict[str, list[str]]:

    # Идея: итерируемся значениям и тк нам нужно
    # ключи сделать значениями, а значения наоборот ключами
    #  мы при помощи setdefault(...) добавляем знач, но меняем местами:
    #   setdefault(v, []).append(k), если знач нет, создаем пустой список.

    res = {}
    for k, v in emp.items():
        #! если ключа v нет создает список и тк "IT" например не ключ, то создается список
        # метод создает в словаре пару: 'IT': [] (записывает пустой словарь) и возвращает ссылку
        # на этот только что созданный список.
        #!
        res.setdefault(v, []).append(k)

    return res


# if __name__ == '__main__':
#     print(employees_dict(employees))






#! 6. Подсчет частоты слов
# Дан список слов. Вернуть словарь, где ключ - слово, а значение -
# сколько раз оно встретилось


def word_counter(data: list[str]) -> dict[str, int]:
    if not isinstance(data, list):
        raise TypeError('')
    if not data:
        raise ValueError('')


    res: dict[str, int] = {}
    for item in data:
        #! 0 - значение по умолчанию, которое вернется,
        #! если ключа item еще нет в словаре,
        #! а '+1' - это увеличение счетчика на единицу за 
        #! текущую находку.
        res[item] = res.get(item, 0) + 1

    return res


#! ЧЕРЕЗ Counter модуля collections
from collections import Counter
def w_coll_counter(data: list[str]) -> dict[str, int]:

    res: dict[str, int] = dict(Counter(data))



#! Задача про list, но оставил, для справки!!!!
def w_counter(data: dict[str, str]) -> dict[str, int]:
    ...
    res: dict[str, int] = {k: len(v) for k, v in data.items()}
    return res


if __name__ == '__main__':
    items = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
    print(word_counter(items))


#! БЕЗ ФУНКЦИЙ (Чисто цикл)

def alg_counter(data: list[str]) -> dict[str, int]:
    res: dict[str, int] = {}

    for item in data:
        if item in res:
            # если есть - увеличиваем кол-во
            res[item] += 1
        else:
            res[item] = 1


#! Если список отсортирован!
def alg_counter_sort(data: list[str]) -> dict[str, int]:

    res: dict[str, int] = {}
    if data:
        count = 0
        for i in range(len(data) - 1):
            if data[i] == data[i+1]:
                count += 1
            else:
                # если элемент уникален.
                res[data[i]] = count
                count = 1

        res[data[-1]] = count #! записываем последний элемент
        #! после цикла




#! 7. Группировка по длине слова (с фильтрацией)
# Собрать словарь: ключ - длина слова, значение - список 
# уникальных слов такой длины в нижнем регистре. Слова
# короче 3 букв не добавлять.

# Ожидаемый результат: {3: ['cat', 'dog', 'ant']
#                       8: ['elephant'],
#                       4: ['lion']}


def group_dict_with_filter(data: list[str]) -> dict[int, list[str]]:
    if not isinstance(data, list):
        raise TypeError('')
    if not data:
        raise ValueError('')


    res: dict[int, list[str]] = {}
    
    for item in data:
        word = item.lower()
        length = len(word)

        if length >= 3:
            words_list = res.setdefault(length, [])

            if word not in words_list:
                words_list.append(word)

    return res

    # for item in data:
    #     if len(word) >= 3:
    #         wl = res.setdefault(len(word), [])

    #         if item.lower() not in wl:
    #             wl.append(item.lower())

    # return res

    

if __name__ == '__main__':
    words = ['Cat', 'dog', 'ELEPHANT', 'cat', 'ant', 'ox',
        'Lion', 'a']

    print(group_dict_with_filter(words))



#! Через defaultdict (самый быстрый и популярный в проде)
from collections import defaultdict

#! defaultdict - умный словарь из модуля collections,
#! который сам автоматически создает пустое значение
#! для нового ключа, если вы пытаетесь обратиться к ключу,
#! которого в словаре еще нет.

#!  обычный dict при обращении к несуществующему ключу
# сразу падает с ошибкой KeyError. А defaultdict не падает - 
# он вызывает переданную ему фабрику (в нашем случае list),
# создает новый пустой список [], кладет его под этим
# ключом и сразу позволяет сделать .append()

def coll_defaultdict_group(data: list[str]) -> dict[int, str]:
    ...
    #! правая часть: "Каждый раз, когда встретишь незнакомый
    #! ключ, вызови list() и положи туда пустой список".
    # res: defaultdict[int, list[str]] = defaultdict(list)

    #! В контексте этой задачи - множество set
    # чтобы оставить уникальные элементы за О(1)
    res: defaultdict[int, set[str]] = defaultdict(set)
    
    for item in data:
        if len(item) >= 3:
            res[len(item)].add(item.lower())

    return {length: list(item_set) for length, item_set 
        in res.items()}


# if __name__ == '__main__':
#     words = ['Cat', 'dog', 'ELEPHANT', 'cat', 'ant', 'ox',
#     'Lion', 'a']

#     print(coll_defaultdict_group(words))


#! Ну или с проверкой на наличие (без set)
def coll_dfd_group(data: list[str]) -> dict[int, str]:

    res: defaultdict[int, list[str]] = defaultdict(list)

    for item in data:
        length = len(item)
        if length >= 3 and item.lower() not in res[length]:
            res[length].append(item.lower())

    return dict(res)

if __name__ == '__main__':
    words = ['Cat', 'dog', 'ELEPHANT', 'cat', 'ant', 'ox',
    'Lion', 'a']

    # print(coll_dfd_group(words))



#! Предварительно убирает дубликаты из входного списка
#! через dict.fromkeys(...) и проверка внутри цикла вообще
#! не нужна, а исходный порядок сохранится:


# words = ["cat", "dog", "cat", "bird"]
#!    dict.fromkeys(words)
#  Питон создает: {'cat': None, 'dog': None, 'bird': None}
#
# Повторное "cat" перезаписывает само себя на том же месте,
#   не меняя порядок.
#

from collections import defaultdict

def group_unique_words(data: list[str]) -> dict[int, list[str]]:

    res: defaultdict[int, list[str]] = defaultdict(list)

    # dict.fromkeys(data) убираем дубликаты заранее, сохраняя
    # порядок
    for item in dict.fromkeys(data):
        res[len(item)].append(item.lower())

    return dict(res)



#! 8. Подсчет общей выручки по товарам
# Дан список кортежей (товар, количество, цена_за_штуку).
# Верните словарь с общей выручкой по каждому товару.

sales = [
    ('Яблоки', 3, 100),
    ('Бананы', 2, 150),
    ('Яблоки', 5, 100),
    ('Груши', 1, 200),
    ('Бананы', 4, 150),
]

# Ожидаемый результат: { 'Яблоки': 800, 
#                        'Бананы': 900, 
#                        'Груши': 200                
#                      }



def revenue_calculation(products: list[tuple[str, int, int]]) -> dict[str, int]:
    if not isinstance(products, list):
        raise TypeError('')
    if not products:
        raise ValueError('')

    res: dict[str, int] = {}

    # проверки не нужны, тк результатом являеется словарь
    # а в словаре все ключи - уникальны.
    #! Через распаковку кортежа
    for name, count, price in products:
        res[name] = res.get(name, 0) + (price * count)

    return res


# if __name__ == '__main__':
#     print(revenue_calculation(sales))


#! Через обращение по индексам 

def revenue_calculation_idx(products: list[tuple[str, int, int]]) -> dict[str, int]:
    res: dict[str, int] = {}

    for row in products:
        name = row[0]
        price = row[1]
        count = row[2]
        res[name] = res.get(name, 0) + (price * count)

    return res


#! defaultdict 

from collections import defaultdict

def sum_products(products: list[tuple[str, int, int]]) -> dict[str, int]:

    res: defaultdict[str, int] = defaultdict(int)

    for name, price, count in products:
        res[name] += price * count

    return dict(res)





#! 9. Фильтрация словаря через

# С помощью генератора словаря оставьте только студентов
# с баллом 4.5 и выше, переведя их имена в верхний регистр.

grades = {
    'Иван': 4.2,
    'Мария': 4.8,
    'Петр': 3.9,
    'Елена': 4.5,
    'Олег': 5.0
}

# Ожидаемый результат: 
#   {'МАРИЯ': 4.8, 'ЕЛЕНА': 4.5, 'ОЛЕГ': 5.0}
#

def students_grades_uppercase(data: dict[str, int]) -> dict[str, int]:
    if not isinstance(data, dict):
        raise TypeError('')
    if not data:
        raise ValueError('')


    student_upper_n_grades : dict[str, float] = {
        name.upper(): grade for name, grade in data.items()
        if grade >= 4.5
    }

    return student_upper_n_grades

# if __name__ == '__main__':
#     print(students_grades_uppercase(grades))



#! 10. Объединение двух словарей со сложением значений
# Объедините два словаря со складскими остатками:
# Если товар есть на обоих складах, сложите его количество

main_stock = {'ноутбук': 5, 'мышь': 12, 'клавиатура': 8}
backup_stock = {'мышь': 4, 'монитор': 3, 'ноутбук': 2}

# Ожидаемый результат: 
#  { 'ноутбук': 7, 
#    'мышь': 16,
#    'клавиатура': 8,
#    'монитор': 3
#  }

def merging_two_dict(first_dict: dict[str, int], second_dict: dict[str, int]) -> dict[str,int]:
    if not (isinstance(first_dict, dict) and isinstance(second_dict, dict)):
        raise TypeError('')

    if not (first_dict and second_dict):
        raise ValueError('')

   
    merged = {
        k: first_dict.get(k, 0) + second_dict.get(k, 0)
        for k in first_dict.keys() | second_dict.keys()
    }

    return merged

# if __name__ == '__main__':
#     print(merging_two_dict(main_stock, backup_stock))


#! Объединение множеств через | возвращает
#! set, поэтому порядок товаров в итоговом словаре становится
#! произвольным (на каждый запуск он может меняться)

#! Если нужен предсказуемый порядок лучше использовать
#  dict.fromkeys():

def merging_two_dict(
    first_dict: dict[str, int],
    second_dict: dict[str, int]
) -> dict[str, int]:

    if not isinstance(first_dict, dict) or not isinstance(second_dict, dict):
        raise TypeError('')
    
    all_keys = dict.fromkeys([*first_dict, *second_dict])
    return {
        k: first_dict.get(k, 0) + second_dict.get(k, 0)
        for k in all_keys
    }

if __name__ == '__main__':
    print(merging_two_dict(main_stock, backup_stock))




#! 11. Поиск самого дорогого товара
# Найти и вернуть название (ключ) самого дорогого товара.

prices = {
    'Кофе': 450,
    'Чай': 320,
    'Какао': 580,
    'Матча': 510,
}

def find_key(data: dict[str, int]) -> str:

    #! (next(iter())) - не копирует весь словарь в памяти,
    #! а мгновенно забирает только первое значение.
    max_k, max_v = next(iter(data.items()))

    for k, v in data.items():
        if v > max_v:
            max_v = v
            max_k = k

    return max_k

# if __name__ == '__main__':
#     print(find_key(prices)) 



def find_key(data: dict[str, int]) -> str:
    return max(data, key=data.get) if data else ''


#! mypy / Pyright
# В строгом режиме проверки типов запись 
#   key=data.get иногда вызывает предупреждение, тк 
# метод dict.get теоритически может вернуть None. 

def find_key(data: dict[str, int]) -> str | None:
    return max(data.items(), key=lambda item: item[1])[0] if data else None


#!!!!!!!!!!!!!!!!!!
# Мой вопрос касательно max(data.items(), key=lambda item: ...)
#! Зачем здесь lambda?
#
#   она нужна тк max() ожидает в аргументе key именно функцию
#   (правило вычисления), а если бы мы написали:
#  
#   key=item[1] - это попытка сразу взять элемент у несуществующей
#   переменной item.

#! lambda -> буквально
def get_price(item):
    return item[1]

#! и затем: max(data.items(), key=get_price)
#!
#! ну или max(data.items(), key=lambda item: item[1])

    
# if __name__ == '__main__':
#     print(find_key(prices))



#! ЕСЛИ НЕ ХОЧЕТСЯ ПИСАТЬ lambda

from operator import itemgetter

def another_func(data: dict[str, int]) -> str:
    return max(data.items(), key=itemgetter(1))[0]




#! 12. Вложенные словари (группировка оценок по предметам)
# Собрать словарь, где ключ - предмет, а значение - список
# всех оценок по этому предмету от всех учеников.

students = {
    'Алиса': {'математика': 5, 'физика': 4},
    'Боб': {'математика': 3, 'физика': 5, 'химия': 4},
    'Чарли': {'математика': 4, 'химия': 5},
}

# Ожидаемый результат: {'математика': [5, 3, 4], 
#                       'физика': [4, 5], 
#                       'химия': [4, 5]
#                       }

def sum_of_grades(stud: dict[str, dict[str, int]]) -> dict[str, int]:

    if not isinstance(stud, dict):
        raise TypeError('')

    if not stud:
        raise ValueError('')

    res: [str, list[int]] = {}

    for inner in stud.values(): # inner - внутр словарь.
        for subj, grade in inner.items():
            res.setdefault(subj, []).append(grade)

    return res


if __name__ == '__main__':
    print(sum_of_grades(students))
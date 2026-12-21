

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
            continue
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


if __name__ == '__main__':
    print(employees_dict(employees))
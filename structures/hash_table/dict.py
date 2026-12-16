

#! dict - словари, неупорядоченный коллекции произвольных
#! объектов с доступом по ключу. Их иногда еще называют
#! ассоциативными массивами или хеш-таблицами.


#!1. Создание
d = {}
d = {'dict': 1, 'dictionary': 2}

#! с помощью функции dict:
d = dict(short='dict', long='dictionary')
d = dict([(1, 1), (2, 4)])
# {1: 1, 2: 4}

# с помощью метода fromkeys:
d = dict.fromkeys(['a', 'b'])
# {'a': None, 'b': None}
d = dict.fromkeys(['a', 'b'], 100)
# {'a': 100, 'b': 100}

#! с помощью генераторов словарей
d = {a: a**2 for a in range(7)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36}


#! 2. Добавление записей и извлечение значений ключей

d = {1: 2, 2: 4, 3: 9}
print(d[1]) # 2

d[4] = 4**2
print(d) # {1: 2, 2: 4, 3: 9, 4: 16}
print(d['1']) # Traceback (most recent call last):
#       file "", line 1, in
#       d['1']
#  KeyError: '1'


#! Методы словарей:

dict.clear() # очищает словарь
dict.copy() # возвращает копию словаря
classmethod dict.fromkeys(seq[, value]) #-  создает словарь 
#   с ключами из seq и значением value (по умолчанию None).

dict.get(key[, default]) # возвращает значение ключа, но если его
    # нет, не бросает исключение, а возвращает default 
    #   (по умолчанию None).

dict.items() # - возвращает пары (ключ, значение)
dict.keys() # - возвращает ключи в словаре.
dict.pop(key[, default]) # - удаляет ключ и возвращает значение.
            # Если ключа нет, возвращает default (по умолчанию бросает исключение)

dict.popitem() # удаляет ключ и возвращает пару (ключ, значение).
            # Если словарь пуст, бросает исключение
            # KeyError. 

dict.setdefault(key[, default]) # возвращает значение ключа,
    # но если его нет, не бросает исключение, а создает
    # ключ со значением default (по умолчанию None).

dict.update([other]) # обновляет словарь, добавляя пары
    # (ключ, значение) из other.
    # Сущесвтующие ключи перезаписываются. Возвращает None
    # (не новый словарь!).

dict.values() # возвращает значения в словаре.



#! Перебор словаря в циклах (for)

d = {'a': 1, 'b': 2, 'c': 3}

#! по ключам (по умолчанию)
for key in d:
    print(key, d[key])

# a 1
# b 2
# c 3

#! то же самое явно через keys();
for key in d.keys():
    print(key)

# a
# b
# c

#! по значениям - values()
for value in d.values():
    print(value)

# 1
# 2
# 3

#! по парам (ключ, значение) - items()
for key, value in d.items():
    print(key, '->', value)

# a -> 1
# b -> 2
# c -> 3

#! 4. Изменение словаря во время цикла
# Изменять значения по существующим ключам МОЖНО:
d = {'a': 1. 'b': 2}
for key in d:
    d[key] *= 10
# {'a': 10, 'b': 20}

# Добавлять или удалять ключи напрямую НЕЛЬЗЯ:
# for key in d:
#   if d[key] == 10:
#       del d[key]
# RuntimeError: dictionary changed size during iteration

# Правильно - перебирать копию ключей через list():
d = {'a': 10, 'b': 20}
for key in list(d.keys()):
    if d[key] == 10:
        del d[key]

# {'b': 20}

#! 5. Полезные паттерны с циклами
words = ['apple', 'banana', 'apple']
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
# {'apple': 2, 'banana': 1}


#! Фильтрация через генератор словарей
d = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
even_d = {k: v for k, v in d.items() if v % 2 == 0}
# {'b': 2, 'd': 4}



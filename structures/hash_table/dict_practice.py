

#! 1. Рекурсивное "уплощение" вложенного словаря (Flatten dict)

# Преобразовать в плоский словарь, склеивая ключи через
# точку 
# Ожидаемый результат:
#   {'user.id': 42, 'user.profile.name': 'Alex', 
#   'user.profile.role': 'dev', 'active': True
#   }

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
        new_key = f"{parent_key}{sep}{k}" if parent_key else str(k)

        # Если значение - непустой словарь
        if isinstance(v, dict) and v:
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))

    return dict(items)

if __name__ == '__main__':
    print(flatten_dict(nasted))

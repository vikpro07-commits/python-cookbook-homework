# ==========================================================
# Домашнее задание: "Открытие и чтение файла, запись в файл"
# Платформа: Нетология
#
# Автор: Viktor
# Дата: 2026
#
# Описание:
# 1. Чтение рецептов из файла и формирование словаря cook_book
# 2. Формирование списка покупок для выбранных блюд
# 3. Объединение текстовых файлов с сортировкой по количеству строк
# ==========================================================
# ============================================
# ЗАДАЧА 1
# Чтение рецептов из файла и формирование cook_book
# ============================================

def load_cook_book(file_path):
    cook_book = {}

    with open(file_path, encoding='utf-8') as file:

        while True:
            dish_name = file.readline().strip()

            if not dish_name:
                break

            ingredient_count = int(file.readline().strip())

            ingredients = []

            for _ in range(ingredient_count):

                ingredient_line = file.readline().strip()

                name, quantity, measure = ingredient_line.split(' | ')

                ingredient_dict = {
                    'ingredient_name': name,
                    'quantity': int(quantity),
                    'measure': measure
                }

                ingredients.append(ingredient_dict)

            cook_book[dish_name] = ingredients

            file.readline()

    return cook_book


# ============================================
# ЗАДАЧА 2
# Получение списка покупок
# ============================================

def get_shop_list_by_dishes(cook_book, dishes, person_count):

    shop_list = {}

    for dish in dishes:

        ingredients = cook_book.get(dish, [])

        for ingredient in ingredients:

            name = ingredient['ingredient_name']
            measure = ingredient['measure']
            quantity = ingredient['quantity'] * person_count

            if name in shop_list:

                shop_list[name]['quantity'] += quantity

            else:

                shop_list[name] = {
                    'measure': measure,
                    'quantity': quantity
                }

    return shop_list


# ============================================
# ЗАДАЧА 3
# Объединение файлов
# ============================================

def merge_files(file_list, result_file):

    files_data = []

    for file_name in file_list:

        with open(file_name, encoding='utf-8') as file:

            lines = file.readlines()

            files_data.append({
                'name': file_name,
                'lines': lines,
                'count': len(lines)
            })

    files_data.sort(key=lambda x: x['count'])

    with open(result_file, 'w', encoding='utf-8') as result:

        for file in files_data:

            result.write(file['name'] + '\n')
            result.write(str(file['count']) + '\n')
            result.writelines(file['lines'])
            result.write('\n')


# ============================================
# ПРИМЕР ИСПОЛЬЗОВАНИЯ
# ============================================

def main():

    cook_book = load_cook_book('recipes.txt')

    print("Cook book:")
    print(cook_book)

    print("\nСписок покупок:")

    shop_list = get_shop_list_by_dishes(
        cook_book,
        ['Запеченный картофель', 'Омлет'],
        2
    )

    print(shop_list)

    merge_files(
        ['1.txt', '2.txt', '3.txt'],
        'result.txt'
    )


if __name__ == "__main__":
    main()
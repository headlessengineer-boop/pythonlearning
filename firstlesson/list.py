from pprint import pprint


products = [
    "Гречка",
    "Макарони",
    "Спагеті",
    "Картопля",
    "Буряк",
    "Морква",
    "Капуста",
    "Цибуля",
    "Часник",
    "Борошно",
    "Яйця",
    "Соняшникова олія",
    "Вершкове масло",
    "Сіль",
    "Перець",
    "Цукор",
    "Оцет",
    "Сода",
    "Чай",
    "Кава"
]

products_sold = []

commands = [
    "1. Показати список наявних товарів",
    "2. Додати новий товар до списку",
    "3. Додати список товарів",
    "4. Видалити товар за ім'ям",
    "5. Видалити товар за номер",
    "6. Показати відсортований список товарів за ім'ям",
    "7. Продати товар",
    "8. Знайти номер товару за ім'ям",
    "9. Показати список проданих товарів",
    "10. Показати історію продажів",
    "11. Вийти з програми"
]

while True:
    pprint(commands)
    comm = input(f"Виберіть дію (цифру) або введіть 'exit' для завершення:\n-> ")
    if comm.lower() == "exit":
        print("Дякуємо що були з нами")
        break

    if int(comm) <= 0 or int(comm) > len(commands):
        print("Ви ввели не вірну дію, спробуйте ще раз")
        input("Натисніть enter для продовження")
        continue

    if int(comm) == 1:
        pprint(products)
        input("Натисніть enter для продовження")

    elif int(comm) == 2:
        new_prod = input("Введи назву товару\n-> ")
        if new_prod not in products:
            products.append(new_prod)
            input(f"Товар '{new_prod}' успішно додано.\nНатисність enter для продовження ")
        else:
            input(f"Товар '{new_prod}' вже є у списку.\nНатисність enter для продовження ")

    elif int(comm) == 3:
        new_prods = input("Enter list through space")
        new_prods = new_prods.split()
        for prod in new_prods:
            if prod not in products:
                products.append(prod)



    elif int(comm) == 4:
        new_prods = input("1")
        new_prods = new_prods.split()
        for prod in new_prods:
            if prod in products:
                products.remove(prod)
    elif int(comm) == 5:
            num = int(input("Введіть номер товару: "))
            if 1 <= num <= len(products):
                removed = products.pop(num - 1)
                print(f"Товар '{removed}' видалено.")
            else:
                print("Товару з таким номером немає.")

    elif int(comm) == 6:
        new_prods = products.sort()
        pprint(products)

    elif int(comm) == 7:
        prod = input("1")
        if prod in products:
            products.remove(prod)
            products_sold.append(prod)
        else:
            print("none")


    elif int(comm) == 8:
            prod = input("")
            if prod in products:
                idx = products.index(prod)
                print(idx + 1, products[idx])
            else:
                print("Нема")
    elif int(comm) == 9:
        pprint(products_sold)
        
    elif int(comm) == 10:
        pprint(products_sold[::-1])
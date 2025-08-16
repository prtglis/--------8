print("завдання 1")
try:
    price= float(input("Введіть початкову ціну: "))
    discount= float(input("Введіть відсоток знижки: "))

    result = price - (price * discount / 100)
    print(f"Фінальна ціна: {result:.2f} грн")
except ValueError:
    print("введено некоректні дані")
finally:
    print("Розрахунок завершено")



print("завдання 2")
try:
    dollar = float(input("Введіть суму у доларах: "))
    rate = float(input("Введіть курс обміну (скільки EUR за 1 USD): "))
    if rate == 0:
        raise Exception("курс обміну не може дорівнювати нулю")
    euro = dollar * rate
    print(f"Сума в євро: {euro:.2f} ")
except ValueError:
    print("введено некоректні дані")
finally:
    print("Операцію завершено")


print("завдання 3")
try:
    grades = input("Введіть оцінки студентів: ")
    grades = [int(x) for x in grades.split()]
    avg = sum(grades) / len(grades)
    print(f"Середня оцінка: {avg:.2f}")
except ValueError:
    print("всі оцінки повинні бути цифрами")
except ZeroDivisionError:
    print("список оцінок пустий")
finally:
    print("завершення")


print("завдання 4")
balance = 1000 
try:
    amount= int(input("Введіть суму для зняття: "))
    if amount <= 0 or amount % 10 != 0 or amount > balance:
        raise Exception("Некоректна сума для зняття")
    balance -= amount
    print(f"Знято: {amount} грн")
    print(f"Залишок на рахунку: {balance} грн")
except ValueError:
    print("введено некоректні дані")
finally:
    print("Транзакцію завершено")


print("завдання 5")
try:
    order_id = input("Введіть номер замовлення: ")
    if not order_id.startswith("ORD") or not order_id[3:].isdigit():
        raise Exception("Неправильний формат номера замовлення")
    print(f"Номер замовлення {order_id} прийнято")
except Exception as ex:
    print("Помилка:", ex)
finally:
    print("Перевірку завершено")


print("завдання 6")
try:
    numbers = input("Введіть послідовність чисел через пробіл: ").split()
    total = 0
    count = 0
    for item in numbers:
        try:
            num = float(item)
            total += num
            count += 1
        except ValueError:
            print(f"Попередження: '{item}' не є числом і буде пропущено")
    average = total / count
    print(f"Сума: {total}")
    print(f"Середнє: {average:.2f}")
except ZeroDivisionError:
    print("Помилка: після фільтрації список порожній")
finally:
    print("Обробку даних завершено")
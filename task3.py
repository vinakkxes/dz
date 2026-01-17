def calculate_order():
    coffee_price = 250
    cake_price = 150
    
    coffee_qty = int(input("Введите количество кофе: "))
    cake_qty = int(input("Введите количество пирожных: "))
    is_regular = input("Постоянный клиент? (да/нет): ").lower() == "да"
    
    total = coffee_qty * coffee_price + cake_qty * cake_price
    print(f"Общая сумма: {total} руб")
    
    discount1 = 0
    if total > 1000:
        discount1 = total * 0.10
        total -= discount1
        print(f"Скидка за сумму: {discount1} руб (10%)")
    
    discount2 = 0
    if is_regular:
        discount2 = total * 0.05
        total -= discount2
        print(f"Доп. скидка постоянному клиенту: {discount2:.2f} руб (5%)")
    
    print(f"Итого к оплате: {total:.2f} руб")

# Пример использования
calculate_order()

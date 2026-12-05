prices = [120, 350, 80, 500]


def calculate_total(numbers):
    # Возвращает сумму всех цен
    return sum(numbers)


def find_expensive(numbers, limit):
    # Возвращает новый список цен, которые строго больше limit
    expensive = []
    for price in numbers:
        if price > limit:
            expensive.append(price)
    return expensive


def apply_discount(numbers, percent):
    # Возвращает новый список цен после скидки, не изменяя исходный список
    discounted = []
    for price in numbers:
        discounted.append(price * (1 - percent / 100))
    return discounted


print("Сумма:", calculate_total(prices))
print("Дороже 200:", find_expensive(prices, 200))
print("После скидки 10 процентов:", apply_discount(prices, 10))
def analyze_numbers(numbers):
    total = sum(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    average = total / len(numbers)
    return total, maximum, minimum, average

# Пример использования
print(analyze_numbers([1, 2, 3, 4, 5]))

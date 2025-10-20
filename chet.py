import random

# Генерируем случайное целое число в диапазоне от 1 до 100
random_number = random.randint(1, 100)

print(f"Случайное число: {random_number}")

# Проверяем на чётность
if random_number % 2 == 0:
    print("Это число чётное.")
else:
    print("Это число нечётное.")
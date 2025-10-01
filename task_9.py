import random

def min_element(numbers):
    if not numbers:
        raise ValueError('Список пуст.')
    minimum = numbers[0]
    for num in numbers:
        if num < minimum:
            minimum = num
    return minimum

def generate_random_list(size, start, end):
    return [random.randint(start, end) for n in range(size)]

nums = generate_random_list(10, -50, 50)
print(f"Случайный список: {nums}")
print(f"Минимальный элемент списка = {min_element(nums)}")
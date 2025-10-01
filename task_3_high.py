def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]

    sequens = [0,1]

    while len(sequens) < n:
        sequens.append(sequens[-1] + sequens[-2])

    return sequens

print(f"Первые 10 чисел Фибоначчи: {fibonacci(10)}")
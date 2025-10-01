def factorial_f(n):

    if n < 0:
        raise ValueError('')

    result = 1
    for i in range(1, n+1):
        result *= i
    return result


print(f"Факториал 5: {factorial_f(5)}")
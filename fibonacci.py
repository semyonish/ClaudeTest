def fibonacci(n: int) -> int:
    """Возвращает n-е число Фибоначчи (0-индексация).

    fibonacci(0) = 0
    fibonacci(1) = 1
    fibonacci(2) = 1
    fibonacci(10) = 55

    Args:
        n: Порядковый номер числа Фибоначчи (>= 0).

    Returns:
        n-е число Фибоначчи.

    Raises:
        ValueError: Если n отрицательное.
    """
    if n < 0:
        raise ValueError(f"n должно быть неотрицательным, получено {n}")

    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    for i in range(11):
        print(f"fibonacci({i}) = {fibonacci(i)}")

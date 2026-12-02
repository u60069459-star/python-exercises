from math import isqrt


def find_q(n: int) -> list[int]:
    """Возвращает все q, удовлетворяющие условию, по возрастанию."""
    return [
        q
        for q in range(2, isqrt(n) + 1)
        if n % (q ** 2) == 0 and n % (q ** 3) != 0
    ]


if __name__ == "__main__":
    n = int(input())
    result = find_q(n)
    if result:
        print(*result)
    else:
        print("Подходящих чисел нет")

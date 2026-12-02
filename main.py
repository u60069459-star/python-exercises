from math import isqrt


def find_q(n: int) -> list[int]:
    return [
        q
        for q in range(2, isqrt(n) + 1)
        if n % (q ** 2) == 0 and n % (q ** 3) != 0
    ]


if __name__ == "__main__":
    try:
        n = int(input())
        if n < 1:
            raise ValueError
    except ValueError:
        print("Ошибка: введите целое число больше нуля.")
    else:
        result = find_q(n)
        if result:
            print(*result)
        else:
            print("Подходящих чисел нет")

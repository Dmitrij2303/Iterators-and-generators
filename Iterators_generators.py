from collections.abc import Iterator


class Fibo:
    def __init__(self) -> None:
        self.a = 0
        self.b = 1

    def __iter__(self) -> Iterator[int]:
        return self

    def __next__(self) -> int:
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        return value


fib = Fibo()
print("Fibo:", end=" ")
for _ in range(10):
    print(next(fib), end=" ")
print()


def integers() -> Iterator[int]:
    n = 0
    while True:
        yield n
        n += 1


gen_int = integers()
print("Integers:", end=" ")
for _ in range(10):
    print(next(gen_int), end=" ")
print()


def is_prime(n: int) -> bool:
    if n < 2:
        return False

    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1

    return True


def primes() -> Iterator[int]:
    n = 2
    while True:
        if is_prime(n):
            yield n
        n += 1


gen_prime = primes()
print("Primes:", end=" ")
for _ in range(10):
    print(next(gen_prime), end=" ")
print()

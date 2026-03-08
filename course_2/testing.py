from functools import lru_cache


class Fib:
    def __init__(self, n) -> None:
        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, s):
        print(f"call for {s}")
        if isinstance(s, int):
            if s < 0:
                s = self.n + s
            if s < 0 or s >= self.n:
                print("I raised error :D")
                raise IndexError
            else:
                return Fib._fib(s)
        else:
            rng = range(*s.indices(self.n))
            return [Fib._fib(i) for i in rng]

    @staticmethod
    @lru_cache(2**10)
    def _fib(n):
        if n < 2:
            return 1
        else:
            return Fib._fib(n - 1) + Fib._fib(n - 2)


fib = Fib(10)
print(fib[5])
print(list(fib))
print(fib[3:10])
try:
    print(fib[123])
except IndexError:
    print("Index out of bounds!")


def fibs(n):
    fib_0 = 1
    yield fib_0
    fib_1 = 1
    yield fib_1
    for _ in range(n - 2):
        fib_0, fib_1 = fib_1 + fib_0, fib_0
        yield fib_0


gen = fibs(10)
for f in gen:
    print(f)

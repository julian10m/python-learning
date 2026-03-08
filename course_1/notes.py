import sys
import time 
import datetime

class Rectangle:
	def __init__(self, width: int, height: int):
		self.height = height
		self.width = width

	@property
	def width(self):
		return self._width

	@width.setter
	def width(self, width):
		if width < 0:
			raise ValueError("No!")
		else:
			self._width = width

def memory_stuff(var):	
    print(id(var), hex(id(var)), sys.getrefcount(var), sys.getsizeof(var))
    # sys.intern()

#TODO: explain better the return
def convert_base(n: int, b: int = 2) -> str:
    '''Converts a decimal number n to its representation in base b'''
    import string 
    digits  = []
    map = string.hexdigits
    while n > 0:
        n, m = divmod(n, b)
        digits.insert(0, m)
    return ''.join((map[d] for d in digits))

def fractions(a, b):
    from fractions import Fraction
    import math
    # Ieee754 - binary64
    # math.fabs()
    # Pep485
    # Bankers rounding
    # Pep327
    print(Fraction(3, 10))
    print(math.isclose(a, b, rel_tol=0.001, abs_tol=1e-7))
    print(math.copysign(a, -b))

def decimal():
    import decimal
    from decimal import Decimal
    
    ctx = decimal.getcontext()
    ctx.prec = 2 # affects math operations
    ctx.rounding = decimal.ROUND_CEILING
    
    a = Decimal('10.111')
    b = Decimal('10.399')
    
    print(a + b)

    with decimal.localcontext() as ctx:
        ctx.prec = 2
        ctx.rounding = decimal.ROUND_DOWN
        a = Decimal('10.111')
        b = Decimal('10.399')
        print(a - b)

def complex_numbers():
    import cmath

    a = complex(1, 2)
    b = 1 + 2j
    print(a.real, a.imag)
    print(b.conjugate())
    cmath.phase(10 + 10j)
    r, alpha = 2, cmath.pi/4
    print(cmath.rect(r, alpha))


def bool(a, b):
    # Bool class -> pep285
    # __bool__(self)
    # __len__(self)
    return a and b / a

def extended_unpacking():
    a, *b = [1, 2, 3]
    print(a, b)

    l1, l2 = [1, 2], [4, 8]
    l = [*l1, *l2]
    print(l)

    a, *b, (c, *d) = [1, 2, 3, "python"]
    print(a, b, c, d)

    d1, d2, d3 = {1:1, 2:2}, {3:3, 4:4}, {5:5}
    d = {**d1, **d2, **d3}
    print(d)

    a, b, (c, d) = [1, 2, [3, 4]]
    print(a, b, c, d)

def arguments():
    def f1(a, b, *args):
        return a + b + sum(args)

    def f2(a, b, c):
        return a + b - c

    print(f1(1, 2, 3, 4))
    
    l = [1, 2, 3]
    print(f2(*l))

def keyword_args():
    def f1(a, b, c):
        return sum([a, b, c])
    
    def f2(a, b, *args, d):
        return sum([a, b, *args]) - d

    def f3(*, d):
        return d+2

    def f4(*, d, **kwargs):
        return {'d': d, **kwargs}

    def f5(a, b, *args, k1, k2='k2', **kargs):
        return a, b, args, k1, k2, kargs

    def f6(fn, *args, rep=1, **kargs):
        start = time.perf_counter()
        for _ in range(rep):
            fn(*args, **kargs)
        return (time.perf_counter() - start) / rep
    
    def f7(n, *, start=0, end):
        l = []
        for i in range(start, end):
            l.append(n**i)
        return l

    def f8(msg, *, dt=None):
        dt = dt or datetime.datetime.utcnow()
        print(f'{dt}: {msg}')

    def factorial(n, cache={}):
        if n < 1:
            return 1
        elif n in cache:
            return cache[n]
        else:
            print(f"Calculating factorial {n}")
            result = n * factorial(n - 1)
            cache[n] = result
            return result

    print(f1(a=1, b=2, c=3))
    print(f2(1, 2, 3, d=6))
    print(f3(d=3))
    print(f4(d=4, a=1, b=2, c=3))
    print(f5(5, 5, 10, 1, 2, 3, k1="k1", k3="k3", k4="k4"))
    print(f6(print, 1, 2, 3, rep=10, sep=';\t', end="***\n"))
    print(f7(2, end=10), f6(f7, n=2, end=10))
    f8("I love pasta!", dt=datetime.datetime.utcfromtimestamp(12312000312))
    print(factorial(3))
    print(factorial(3))
    print(factorial(4))

#jojo
#TODO: many
def functions_part():
    # Pepe 257 -> docstrings
    # func.__doc__
    # PEP 3107
    # func.__annotations__
    # Sphinx

    # Possible but not so useful for the IDE!
    # def f0(a: "useless", b: "a jojo") -> "jojo":
    #     pass

    def f1(a: int, b: int) -> int:
        pass

    def f2(a: str = "love", b: int = 40) -> str:
        pass
    
    def f3():
        lambda: 10
        lambda x: x * 2
        lambda x, y=10: x + y
        lambda x, *args, y, **kwargs: (x, *args, y, kwargs)
    
    # help(f0)
    print(dir(f3))
    print(f3.__code__.co_varnames)

def inspect_stuff():
    import inspect

    # I am a comment after
    def convert_base(n: int, b: int = 2) -> str:
        # I am a comment after
        '''Converts a decimal number n to its representation in base b'''
        import string 
        digits  = []
        map = string.hexdigits
        while n > 0:
            n, m = divmod(n, b)
            digits.insert(0, m)
        return ''.join((map[d] for d in digits))

    print(inspect.getcomments(convert_base))
    for v in inspect.signature(convert_base).parameters.values():
        print(v.name)
        print(v.annotation)
        print(v.default)
        print(v.kind)

    print(callable(convert_base))
    # __new__(x, y) -> __init__(self, x, y), __call__(self, a)

def functools_stuff():
    from functools import reduce, partial

    def factorial(n):
        return reduce(lambda x, y: x * y, range(1, n+1))

    def pow(b, e):
        return b ** e

    def dist2(p1, p2):
        return (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2

    def f8():
        from operator import attrgetter, methodcaller
        s = 'python'
        f = attrgetter('upper')
        print(f(s)())
        print(methodcaller('upper')(s))

    print(factorial(5))
    square = partial(pow, e=2)
    cube = partial(pow, e=3)
    dist2_origin = partial(dist2, (0, 0))
    print(square(b=5))
    print(cube(5))
    print(sorted([(0, 0), (10, 10), (1, 1), (3, 2), (2, 0)], key=dist2_origin))
    f8()

def scopes():
    # Builtin, global, local -> lexical scope
    # nonlocal -> no local nor global.
    # At compile time, assignments are spotted and variables' scope marked.
    # free variables -> taken from another scope -> extended scope
    x = 10
    def outer():
        x = 20
        
        def inner0():
            # assignment -> x marked as local
            x = 30
            print(x)

        def inner2():
            # x marked as global
            global x 
            print(x)
            x = 20

        def inner1():
            # x marked as nonlocal
            nonlocal x 
            print(x)
            x = 100         

def closures():
    # Closures -> when we return a function, we actually return the closure.
    # Even though the outer function ends, the inner one still can access variables
    # that had been defined in the outer scope. The scope of the variable is shared,
    # that is, the labels are different but their value, the object they refer to,
    # is the same! 
    # Python cell -> assignments create intermediate object that points to the actual object...
    def outer(): # --> higher-order function
        x, y = 10, "20"
        def inner():
            a = 10
            print(a, x, y)
        return inner
    
    def outer2():
        counter = 0
        def inner():
            nonlocal counter
            counter += 1
            return counter
        return inner

    def outer3():
        # Shared extended scopes -> counter is a shared free variable
        counter = 0
        def inner1():
            nonlocal counter
            counter += 1
            return counter

        def inner2():
            nonlocal counter
            counter -= 1
            return counter

        return inner1, inner2

    def adder(x):
        print(id(x))
        def inner(n):
            return n + x 
        return inner 

    fn = outer()
    fn()
    print(fn.__code__.co_freevars)
    print(fn.__closure__)

    # Multiple instances of closures
    fn2a = outer2()
    fn2b = outer2()
    print(fn2a(), fn2a(), fn2a())
    print(fn2b(), fn2b(), fn2b())

    # Shared extended scopes -> they share a free variable
    fn3a, fn3b = outer3()
    print(fn3a(), fn3a(), fn3a())
    print(fn3b(), fn3b(), fn3b())

    add_1 = adder(1)
    add_2 = adder(2)
    add_3 = adder(3)

    print(add_1(10), add_2(10), add_3(10))

    # Still works because i is a parameter of adder.
    # When x is assined locally the value of i, a different object is created.
    adders = []
    for i in range(1, 4):
        adders.append(adder(i))
    print(adders[0].__closure__)
    print(adders[1].__closure__)
    print(adders[2].__closure__)        
    print(*[add_x(10) for add_x in adders])

    # Shared scope! -> i is not a parameter of the lambda function
    # and thus a closure is created for each iteration. However, i 
    # is always the same variable, and thus the value to which the 
    # first functions point to is changes! In other words, the example
    # is similar to what we see below: it is clear that the reference to
    # the variable i is the same for all functions.
    # def func():
    #     def inner(x):
    #         return x + i
    #     return inner

    # adders = [] 
    # for i in range(1, 4):
    #     adders.append(func())
    # print(*[add_x(10) for add_x in adders])    
    adders = []
    for i in range(1, 4):
        adders.append(lambda x: x + i)

    print(adders[0].__closure__)
    print(adders[1].__closure__)
    print(adders[2].__closure__)
    print(*[add_x(10) for add_x in adders])

    adders = []
    for i in range(1, 4):
        # the default value is determined at creation time,
        # so while iterating, and hence y stores the current
        # value of i...but y is a local variable, hence no
        # closure is created!
        adders.append(lambda x, y=i: x + y)

    print(adders[0].__closure__)
    print(adders[1].__closure__)
    print(adders[2].__closure__)
    print(*[add_x(10) for add_x in adders])

def closures_apps():
    def averager():
        count = 0
        total = 0
        def inner(x):
            nonlocal count, total
            total += x
            count += 1
            return total / count
        return inner

    a, b = averager(), averager()
    print(a(10), a(20), a(3))
    print(b(1), b(2), b(3))

    def timer():
        start = time.perf_counter()
        def inner():
            return time.perf_counter() - start
        return inner

    t1 = timer()
    # time.sleep(1)
    print(t1())

    def counter(initial_value=0):
        def inner(incrementer=1):
            nonlocal initial_value
            initial_value += incrementer
            return initial_value
        return inner

    c1 = counter()
    c1(), c1(), c1()
    print(c1())

    def func_counter(fn, counters):
        count = 0
        def inner(*args, **kargs):
            nonlocal count
            count += 1
            counters[fn] = count
            return fn(*args, **kargs)
        return inner

    c = dict()
    add = func_counter(lambda x, y: x + y, c)
    mul = func_counter(lambda x, y: x * y, c)
    print(add(3,5), add(1,1), add(0,3))
    print(mul(9, 9))
    print(c)

def decorators_stuff():
    from functools import wraps

    def meh_counter(fn):
        count = 0
        def inner(*args, **kargs):
            nonlocal count
            count += 1
            print(f"has been used {count} times")
            return fn(*args, **kargs)
        inner.__name__ = fn.__name__
        inner._doc__ = fn.__doc__
        # help(inner) will still show the bad signature
        return inner

    def counter(fn):
        count = 0
        def inner(*args, **kargs):
            nonlocal count
            count += 1
            print(f"has been used {count} times")
            return fn(*args, **kargs)
        inner = wraps(fn)(inner)
        return inner

    def super_counter(fn):
        count = 0
        @wraps(fn)
        def inner(*args, **kargs):
            nonlocal count
            count += 1
            print(f"has been used {count} times")
            return fn(*args, **kargs)
        return inner        

    @super_counter
    def add(x, y):
        '''Returns the sum of x and y'''
        return x + y    

    print(add.__name__)
    print(add.__doc__)
    # help(add) --> here it is fixed :D

def decorators_apps():
    def timed(fn):
        from time import perf_counter
        from functools import wraps

        @wraps(fn)
        def inner(*args, **kwargs):
            start = perf_counter()
            result = fn(*args, **kwargs)
            elapsed = perf_counter() - start

            args_ = [str(arg) for arg in args]
            kwargs_ = [f"{k}:{v}" for (k, v) in kwargs.items()]
            all_args = ", ".join(args_ + kwargs_)
            print(f"{fn.__name__}({all_args}) took {elapsed}s to run")
            return result
        return inner
    
    def logged(fn):
        from functools import wraps
        from datetime import datetime, timezone

        @wraps(fn)
        def inner(*args, **kwargs):
            args_ = [str(arg) for arg in args]
            kwargs_ = [f"{k}:{v}" for (k, v) in kwargs.items()]
            all_args = ", ".join(args_ + kwargs_)
            result = fn(*args, **kwargs)
            print(f"{datetime.now(timezone.utc)}: {fn.__name__}({all_args})")
            return result
        return inner

    @logged
    @timed
    def fact(n):
        from functools import reduce
        from operator import mul
        return reduce(mul, range(1, n + 1))

    def fibonacci_recursive(n):
        if n <= 2:
            return 1
        else:
            return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)

    def fibonacci_recursive_cached(n, cache={1:1, 2:1}):
        if not n in cache:
            cache[n] = fibonacci_recursive_cached(n-1) + fibonacci_recursive_cached(n-2)
        return cache[n]
    
    class Fib:
        def __init__(self) -> None:
            self.cache = {1:1, 2:1}

        def __call__(self, n):
            if n not in self.cache:
                self.cache[n] = self(n -1) + self(n -2)
            return self.cache[n]   

    @timed
    def class_fib():
        cache = {1:1, 2:1}
        def calc_fib(n):
            if n not in cache:
                cache[n] = calc_fib(n -1) + calc_fib(n - 2)
            return cache[n]
        return calc_fib

    def memoized_fib(fib):
        cache = {1:1, 2:1}
        def inner(n):
            if n not in cache:
                cache[n] = fib(n)
            return cache[n]
        return inner    

    @memoized_fib
    def fib(n):
        print(f"Calculating fib({n})...")
        return 1 if n < 3 else fib(n - 1) + fib(n - 2)

    def memoize(fn):
        cache = dict()
        def inner(n):
            if n not in cache:
                cache[n] = fn(n)
            return cache[n]
        return inner    

    @memoize
    def mem_fib(n):
        print(f"Calculating fib({n})...")
        return 1 if n < 3 else mem_fib(n - 1) + mem_fib(n - 2)

    from functools import lru_cache

    @lru_cache()
    def lru_fib(n):
        print(f"Calculating fib({n})...")
        return 1 if n < 3 else lru_fib(n - 1) + lru_fib(n - 2)

    @timed
    def fibo_loop(n):
        if n <= 2:
            return 1
        fib_1, fib_2 = 1, 1
        for i in range(3, n + 1):
            fib_1, fib_2 = fib_2, fib_1 + fib_2
        return fib_2

    @timed
    def fibo_reduce(n):
        if n <= 2:
            return 1
        from functools import reduce
        return reduce(lambda x, _: (x[0] + x[1], x[0]),[i for i in range(3, n + 1)], (1, 1))[0]

    @timed
    def fibo_recusive(n):
        return fibonacci_recursive(n)

    @timed
    def fibo_recusive_cached(n):
        return fibonacci_recursive_cached(n)

    print(fibo_recusive(30))
    print(fibo_recusive_cached(30))
    print(Fib()(30))
    print(class_fib()(30))
    print(fibo_loop(30))
    print(fibo_reduce(30))
    print(fact(5))
    print(mem_fib(30))
    print(lru_fib(30))

def decorator_factory():
    def timed(reps):
        from time import perf_counter
        from functools import wraps
        def decorator(fn):
            @wraps(fn)
            def inner(*args, **kwargs):
                total_time = 0
                for i in range(reps):
                    start = perf_counter()
                    result = fn(*args, **kwargs)
                    elapsed = perf_counter() - start
                    total_time += elapsed
                avg_time = total_time / reps
                args_ = [str(arg) for arg in args]
                kwargs_ = [f"{k}:{v}" for (k, v) in kwargs.items()]
                all_args = ", ".join(args_ + kwargs_)
                print(f"{fn.__name__}({all_args}) run {reps} time(s) and on average took {avg_time}s to run")
                return result
            return inner
        return decorator

    def fib_rec(n):
        return 1 if n < 3 else fib_rec(n - 1) + fib_rec(n - 2)

    @timed(10)
    def fib(n):
        return fib_rec(n)

    class MyClass:
        def __init__(self, a, b):
            self.a = a
            self.b = b

        def __call__(self, fn):
            def inner(*args, **kwargs):
                print(f"Running with a={self.a}, b={self.b}")
                return fn(*args, **kwargs)
            return inner

    @MyClass(10, 20)
    def myFunc(s):
        print(f"Testing {s}")
    
    def newMethod(self, bla):
        print(f"I say {bla}")

    def dec(cls):
        cls.speak = newMethod
        return cls

    @dec
    class aDecoratedClass:
        def __init__(self, a, b):
            self.a = a
            self.b = b
            
        def express(self):
            print(f"I am defined with a={self.a}, b={self.b}")

    from math import sqrt
    from functools import total_ordering
    
    @total_ordering
    class Point:
        def __init__(self, x, y):
            self.x = x
            self.y = y

        def __abs__(self):
            return sqrt(self.x ** 2 + self.y ** 2)

        def __eq__(self, __o):
            if isinstance(__o, self.__class__):
                return self.x == __o.x and self.y == __o.y
            return False

        def __lt__(self, other):
            if isinstance(other, self.__class__):
                return abs(self) < abs(other)
            return NotImplemented
            
    from html import escape
    from functools import singledispatch
    from collections.abc import Sequence
    @singledispatch
    def htmlize(something):
        return escape(str(something))

    @htmlize.register(int)
    def _(n):
        return f"{n}<i>{hex(n)}</i>"

    @htmlize.register(str)
    def _(s):
        return escape(s).replace("\n", "<br>\n")

    @htmlize.register(Sequence)
    def _(s):
        return "<ul>\n" + '\n'.join((f"<li>{htmlize(el)}</li>" for el in s)) + "\n</ul>"

    print(fib(10))
    myFunc("decorators with classes")
    obj = aDecoratedClass(100, 30)
    obj.speak("love, love, love")
    p1, p2, p3 = Point(2, 3), Point(2, 3), Point(0, 0)
    print(p1 < p2)
    print(p2 < p3)
    print(p1 is p2, p1 == p2)
    print(p1 <= p2)
    print(htmlize("python >> Java"))
    print(htmlize((1, 2, 3)))

memory_stuff(123)
convert_base(9, 2)
fractions(0.1 * 3, 0.3)
decimal()
complex_numbers()
extended_unpacking()
arguments()
keyword_args()
functions_part()
functools_stuff()

closures()
adders = []
for i in range(1, 4):
    adders.append(lambda x: x + i)

print(adders[0].__closure__)
print(adders[1].__closure__)
print(adders[2].__closure__)
print(*[add_x(10) for add_x in adders])

closures_apps()
decorators_stuff()
decorators_apps()
decorator_factory()

from collections import namedtuple

Point2D = namedtuple("Point2D", "x y")
pt1 = Point2D(11, 20)
pt2 = Point2D(10, 30)

print(pt1)
print(pt2 > pt1)
def caching_fibonacci():
    """
    Returns a Fibonacci function with caching to optimize performance.
    """
    cache = {}

    def fibonacci(n) -> int:
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


fibonacci_func = caching_fibonacci()

print(fibonacci_func(15))

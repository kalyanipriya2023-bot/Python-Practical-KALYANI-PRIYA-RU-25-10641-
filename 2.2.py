

OPERATIONS_COUNT = 0


def track_op(fn):
    def wrapper(*args, **kwargs):
        global OPERATIONS_COUNT
        OPERATIONS_COUNT += 1
        return fn(*args, **kwargs)
    return wrapper


@track_op
def factorial(n: int) -> int:
    return 1 if n <= 1 else n * factorial(n - 1)


@track_op
def fibonacci_series(n: int) -> list[int]:
    def fib(k: int) -> int:
        return k if k <= 1 else fib(k - 1) + fib(k - 2)
    return [fib(i) for i in range(n)]


@track_op
def recursive_sum(arr: list[int]) -> int:
    return 0 if not arr else arr[0] + recursive_sum(arr[1:])


@track_op
def binary_search(arr: list[int], target: int, low: int = 0, high: int | None = None) -> int:
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)


def price_adjuster(values: list[int], discount: float = 0.1, scale: int = 2) -> list[float]:
    non_neg = list(filter(lambda x: x >= 0, values))
    evens = list(filter(lambda x: x % 2 == 0, non_neg))
    transformed = list(map(lambda x: round((x * (1 - discount)) ** scale, 2), evens))
    return transformed


if __name__ == "__main__":
    data = [-15, 10, 25, 40, -5, 60]
    print("Factorial(5):", factorial(5))
    print("Fibonacci(6):", fibonacci_series(6))
    print("Recursive Sum:", recursive_sum([10, 20, 30, 40]))
    print("Binary Search(40):", binary_search([10, 20, 30, 40, 50], target=40))
    print("Pipeline Output:", price_adjuster(data, discount=0.1, scale=2))
    print("Total Operations Tracked:", OPERATIONS_COUNT)
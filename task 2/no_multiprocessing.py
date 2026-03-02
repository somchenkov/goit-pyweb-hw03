import math
import time

def get_divisors(num):
    divisors = []
    for i in range(1, int(math.isqrt(num)) + 1):
        if num % i == 0:
            divisors.append(i)
            if i != num // i:
                divisors.append(num // i)
    return sorted(divisors)

def factorize(*numbers):
    result = []
    for number in numbers:
        result.append(get_divisors(number))

    return result





if __name__ == "__main__":
    numbers = [10_000_000 + i for i in range(50_000)]
    start = time.perf_counter()
    # a, b, c, d = factorize(*numbers)
    result = factorize(*numbers)
    print("No multiprocessing:", time.perf_counter() - start)

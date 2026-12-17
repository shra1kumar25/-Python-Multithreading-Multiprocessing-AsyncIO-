import time
from concurrent.futures import ThreadPoolExecutor


def calculate_square(number):
    print(f"Calculating square of {number}")
    time.sleep(2)
    return number * number


with ThreadPoolExecutor(max_workers=3) as executor:

    future1 = executor.submit(calculate_square, 5)
    future2 = executor.submit(calculate_square, 10)
    future3 = executor.submit(calculate_square, 15)

    print("Results:")

    print(future1.result())
    print(future2.result())
    print(future3.result())
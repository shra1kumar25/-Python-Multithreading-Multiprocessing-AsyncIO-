import os
import time
import multiprocessing


def calculate_square(number):
    print(
        f"Process {os.getpid()} calculating square of {number}",
        flush=True
    )

    time.sleep(1)

    return number * number


if __name__ == "__main__":

    numbers = [5, 10, 15, 20, 25, 30]

    with multiprocessing.Pool(processes=3) as pool:

        print("Worker Process IDs:", [p.pid for p in pool._pool])

        results = pool.map(calculate_square, numbers)

    print("Square Results:", results)
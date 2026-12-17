import os
import time
from concurrent.futures import ProcessPoolExecutor


def calculate_square(number):
    print(
        f"Process {os.getpid()} calculating {number}"
    )

    time.sleep(1)

    return number * number


if __name__ == "__main__":

    numbers = [5, 10, 15, 20, 25, 30]

    start_time = time.time()

    with ProcessPoolExecutor(max_workers=3) as executor:

        results = list(
            executor.map(calculate_square, numbers)
        )

    end_time = time.time()

    print("Input Numbers:", numbers)
    print("Square Results:", results)

    print(
        f"Total Execution Time: "
        f"{end_time - start_time:.2f} seconds"
    )
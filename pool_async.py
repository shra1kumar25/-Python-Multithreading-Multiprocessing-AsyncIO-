import multiprocessing
import os
import time


def calculate_square(number):
    print(f"Process {os.getpid()} calculating {number}")

    time.sleep(2)

    return number * number


if __name__ == "__main__":

    with multiprocessing.Pool(processes=3) as pool:

        # Submit individual tasks
        result1 = pool.apply_async(calculate_square, (5,))
        result2 = pool.apply_async(calculate_square, (10,))

        print("Individual tasks submitted")

        print("Apply Async Results:")
        print(result1.get())
        print(result2.get())

        # Submit multiple tasks
        numbers = [15, 20, 25, 30]

        async_results = pool.map_async(
            calculate_square,
            numbers
        )

        print("Multiple tasks submitted")

        print("Map Async Results:")
        print(async_results.get())

    print("All tasks completed")
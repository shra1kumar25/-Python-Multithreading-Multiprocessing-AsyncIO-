import multiprocessing
import os


def calculate_square(number):
    print(f"Process {os.getpid()} processing {number}")
    return number * number


if __name__ == "__main__":

    with multiprocessing.Pool(processes=3) as pool:

        # Execute one task
        result1 = pool.apply(calculate_square, (5,))

        print("Apply Result:", result1)

        # Execute multiple tasks
        numbers = [10, 20, 30, 40, 50]

        results = pool.map(calculate_square, numbers)

        print("Map Results:", results)
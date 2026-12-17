import os
import time
import multiprocessing


def task(name):
    print(f"{name} started")
    print(f"{name} Process ID: {os.getpid()}")

    time.sleep(2)

    print(f"{name} completed")


if __name__ == "__main__":

    start_time = time.time()

    p1 = multiprocessing.Process(target=task, args=("Task 1",))
    p2 = multiprocessing.Process(target=task, args=("Task 2",))
    p3 = multiprocessing.Process(target=task, args=("Task 3",))

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    end_time = time.time()

    print(f"Total execution time: {end_time - start_time:.2f} seconds")
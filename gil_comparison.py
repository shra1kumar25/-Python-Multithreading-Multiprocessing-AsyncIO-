import time
import threading
import multiprocessing


COUNT = 10_000_000


def calculate(_=None):
    total = 0

    for i in range(COUNT):
        total += i

    return total


def run_sequential():
    start = time.time()

    calculate()
    calculate()

    print(
        "Sequential Time:",
        round(time.time() - start, 2),
        "seconds"
    )


def run_threads():
    start = time.time()

    t1 = threading.Thread(target=calculate)
    t2 = threading.Thread(target=calculate)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print(
        "Multithreading Time:",
        round(time.time() - start, 2),
        "seconds"
    )


def run_processes():
    start = time.time()

    with multiprocessing.Pool(2) as pool:
        pool.map(calculate, [1, 2])

    print(
        "Multiprocessing Time:",
        round(time.time() - start, 2),
        "seconds"
    )


if __name__ == "__main__":

    run_sequential()
    run_threads()
    run_processes()
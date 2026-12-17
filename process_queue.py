import multiprocessing
import os
import time


def producer(queue):
    for number in range(1, 6):
        print(f"Producer sending: {number}")
        queue.put(number)

    queue.put(None)


def consumer(queue):
    while True:
        number = queue.get()

        if number is None:
            break

        print(
            f"Consumer received: {number} "
            f"| Square: {number ** 2}"
        )


if __name__ == "__main__":

    queue = multiprocessing.Queue()

    p1 = multiprocessing.Process(
        target=producer,
        args=(queue,)
    )

    p2 = multiprocessing.Process(
        target=consumer,
        args=(queue,)
    )

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    queue.close()

    print("Queue processing completed")
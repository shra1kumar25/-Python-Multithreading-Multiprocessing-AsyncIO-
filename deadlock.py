import threading
import time

lock_a = threading.Lock()
lock_b = threading.Lock()


def task1():
    with lock_a:
        print("Task 1 acquired Lock A")
        time.sleep(1)

        print("Task 1 waiting for Lock B")

        with lock_b:
            print("Task 1 acquired Lock B")


def task2():
    with lock_b:
        print("Task 2 acquired Lock B")
        time.sleep(1)

        print("Task 2 waiting for Lock A")

        with lock_a:
            print("Task 2 acquired Lock A")


t1 = threading.Thread(target=task1, daemon=True)
t2 = threading.Thread(target=task2, daemon=True)

t1.start()
t2.start()

t1.join(timeout=3)
t2.join(timeout=3)

if t1.is_alive() or t2.is_alive():
    print("Deadlock detected!")
else:
    print("Tasks completed successfully")
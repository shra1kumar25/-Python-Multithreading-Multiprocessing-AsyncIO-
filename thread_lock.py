import threading

balance = 0

lock = threading.Lock()


def deposit():
    global balance

    for _ in range(100000):
        with lock:
            balance += 1


t1 = threading.Thread(target=deposit)
t2 = threading.Thread(target=deposit)
t3 = threading.Thread(target=deposit)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("Final Balance:", balance)
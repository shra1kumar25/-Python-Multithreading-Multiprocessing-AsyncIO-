import multiprocessing
import os


def sender(connection):
    print("Sender Process:", os.getpid())

    connection.send("Hello from Sender")
    connection.send(100)
    connection.send([10, 20, 30])

    connection.close()


def receiver(connection):
    print("Receiver Process:", os.getpid())

    message1 = connection.recv()
    message2 = connection.recv()
    message3 = connection.recv()

    print("Received Message:", message1)
    print("Received Number:", message2)
    print("Received List:", message3)

    connection.close()


if __name__ == "__main__":

    parent_conn, child_conn = multiprocessing.Pipe()

    p1 = multiprocessing.Process(
        target=sender,
        args=(child_conn,)
    )

    p2 = multiprocessing.Process(
        target=receiver,
        args=(parent_conn,)
    )

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Pipe communication completed")
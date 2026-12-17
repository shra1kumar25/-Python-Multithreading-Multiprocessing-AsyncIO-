import asyncio
import threading
import time


def thread_worker(loop):
    print("Worker thread started")

    time.sleep(1)

    loop.call_soon_threadsafe(
        print,
        "Callback scheduled safely from worker thread!"
    )


async def main():
    loop = asyncio.get_running_loop()

    print("Main event loop started")

    worker = threading.Thread(
        target=thread_worker,
        args=(loop,)
    )

    worker.start()

    await asyncio.sleep(2)

    worker.join()

    print("Main event loop completed")


asyncio.run(main())

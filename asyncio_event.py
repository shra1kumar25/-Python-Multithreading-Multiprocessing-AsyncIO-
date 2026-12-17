import asyncio


async def worker(event):
    print("Worker: Waiting for signal...")

    await event.wait()

    print("Worker: Signal received!")
    print("Worker: Processing task...")


async def main():
    event = asyncio.Event()

    worker_task = asyncio.create_task(worker(event))

    await asyncio.sleep(2)

    print("Main: Sending signal...")

    event.set()

    await worker_task


asyncio.run(main())

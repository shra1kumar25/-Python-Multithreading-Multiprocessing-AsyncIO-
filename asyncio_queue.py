import asyncio


async def producer(queue):
    for number in range(1, 6):
        print(f"Producing task {number}")
        await queue.put(number)

    # Stop signals for two consumers
    await queue.put(None)
    await queue.put(None)


async def consumer(name, queue):
    while True:
        item = await queue.get()

        try:
            if item is None:
                print(f"{name} stopping")
                return

            print(f"{name} processing task {item}")
            await asyncio.sleep(1)

        finally:
            queue.task_done()


async def main():
    queue = asyncio.Queue()

    await asyncio.gather(
        producer(queue),
        consumer("Worker 1", queue),
        consumer("Worker 2", queue)
    )

    await queue.join()
    print("All tasks completed!")


asyncio.run(main())

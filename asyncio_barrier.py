import asyncio


async def worker(name, barrier):
    print(f"{name}: Preparing...")

    await asyncio.sleep(2)

    print(f"{name}: Ready and waiting!")

    await barrier.wait()

    print(f"{name}: Starting next phase!")


async def main():
    barrier = asyncio.Barrier(3)

    await asyncio.gather(
        worker("Worker 1", barrier),
        worker("Worker 2", barrier),
        worker("Worker 3", barrier)
    )


asyncio.run(main())

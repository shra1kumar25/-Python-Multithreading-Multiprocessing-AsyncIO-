import asyncio

counter = 0
lock = asyncio.Lock()


async def increment(name):
    global counter

    for _ in range(1000):
        async with lock:
            current = counter
            await asyncio.sleep(0)
            counter = current + 1

    print(f"{name} completed")


async def main():
    tasks = [
        increment("Task 1"),
        increment("Task 2"),
        increment("Task 3"),
        increment("Task 4"),
        increment("Task 5")
    ]

    await asyncio.gather(*tasks)

    print("Final counter:", counter)


asyncio.run(main())

import asyncio


async def fetch_data(name, delay):
    print(f"{name} started")

    await asyncio.sleep(delay)

    print(f"{name} completed")

    return f"{name} result"


async def main():
    tasks = [
        asyncio.create_task(fetch_data("Task 1", 3)),
        asyncio.create_task(fetch_data("Task 2", 1)),
        asyncio.create_task(fetch_data("Task 3", 2))
    ]

    for completed in asyncio.as_completed(tasks):
        result = await completed
        print("Received:", result)


asyncio.run(main())

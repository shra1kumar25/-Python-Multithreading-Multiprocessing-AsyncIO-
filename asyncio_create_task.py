import asyncio


async def task(name, delay):
    print(f"{name} started")

    await asyncio.sleep(delay)

    print(f"{name} completed")


async def main():
    task1 = asyncio.create_task(task("Task 1", 2))
    task2 = asyncio.create_task(task("Task 2", 3))

    print("Both tasks scheduled")

    await task1
    await task2


asyncio.run(main())

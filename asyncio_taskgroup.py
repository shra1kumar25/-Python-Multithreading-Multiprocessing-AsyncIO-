import asyncio


async def task(name, delay):
    print(f"{name} started")

    await asyncio.sleep(delay)

    print(f"{name} completed")


async def main():
    async with asyncio.TaskGroup() as group:
        group.create_task(task("Task 1", 3))
        group.create_task(task("Task 2", 1))
        group.create_task(task("Task 3", 2))

    print("All tasks completed!")


asyncio.run(main())

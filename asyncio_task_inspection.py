import asyncio


async def worker():
    current = asyncio.current_task()

    print(f"{current.get_name()} is running")

    await asyncio.sleep(2)

    print(f"{current.get_name()} completed")


async def main():
    task1 = asyncio.create_task(worker(), name="Worker-1")
    task2 = asyncio.create_task(worker(), name="Worker-2")

    print("Active tasks:")

    for task in asyncio.all_tasks():
        print(task.get_name())

    await asyncio.gather(task1, task2)


asyncio.run(main())

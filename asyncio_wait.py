import asyncio


async def task(name, delay):
    print(f"{name} started")

    await asyncio.sleep(delay)

    print(f"{name} completed")
    return f"{name} result"


async def main():
    tasks = [
        asyncio.create_task(task("Task 1", 3)),
        asyncio.create_task(task("Task 2", 1)),
        asyncio.create_task(task("Task 3", 2))
    ]

    done, pending = await asyncio.wait(
        tasks,
        return_when=asyncio.FIRST_COMPLETED
    )

    print("\nFirst completed task:")

    for completed_task in done:
        print(completed_task.result())

    print("\nWaiting for remaining tasks...")

    results = await asyncio.gather(*pending)
    print("Remaining results:", results)


asyncio.run(main())

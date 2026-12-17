import asyncio
import time


def blocking_task(name):
    print(f"{name} started")

    time.sleep(2)

    print(f"{name} completed")

    return f"{name} result"


async def main():
    results = await asyncio.gather(
        asyncio.to_thread(blocking_task, "Task 1"),
        asyncio.to_thread(blocking_task, "Task 2"),
        asyncio.to_thread(blocking_task, "Task 3")
    )

    print("\nResults:")
    print(results)


asyncio.run(main())

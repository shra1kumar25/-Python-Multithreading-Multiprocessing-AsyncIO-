import asyncio


async def worker(name, delay, should_fail=False):
    print(f"{name} started")

    try:
        await asyncio.sleep(delay)

        if should_fail:
            raise ValueError(f"{name} failed!")

        print(f"{name} completed")

    except asyncio.CancelledError:
        print(f"{name} was cancelled!")
        raise


async def main():
    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(worker("Task 1", 1))
            group.create_task(worker("Task 2", 2, should_fail=True))
            group.create_task(worker("Task 3", 3))

    except* ValueError as errors:
        for error in errors.exceptions:
            print(f"Handled error: {error}")


asyncio.run(main())

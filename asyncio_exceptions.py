import asyncio


async def fetch_data(name, fail=False):
    print(f"{name} started")

    await asyncio.sleep(1)

    if fail:
        raise ValueError(f"{name} failed!")

    print(f"{name} completed")

    return f"{name} result"


async def main():
    results = await asyncio.gather(
        fetch_data("Task 1"),
        fetch_data("Task 2", fail=True),
        fetch_data("Task 3"),
        return_exceptions=True
    )

    print("\nResults:")

    for result in results:
        if isinstance(result, Exception):
            print(f"Error: {result}")
        else:
            print(f"Success: {result}")


asyncio.run(main())

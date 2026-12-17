import asyncio


async def fetch_data():
    print("Fetching data...")

    await asyncio.sleep(2)

    return "Data fetched successfully!"


def task_completed(task):
    print("Callback executed!")
    print("Result:", task.result())


async def main():
    task = asyncio.create_task(fetch_data())

    task.add_done_callback(task_completed)

    print("Task scheduled...")

    await task


asyncio.run(main())

import asyncio


async def long_running_task():
    try:
        print("Task started...")

        await asyncio.sleep(10)

        print("Task completed!")

    except asyncio.CancelledError:
        print("Task was cancelled!")
        raise


async def main():
    task = asyncio.create_task(long_running_task())

    await asyncio.sleep(2)

    print("Cancelling task...")

    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        print("Cancellation handled successfully!")


asyncio.run(main())

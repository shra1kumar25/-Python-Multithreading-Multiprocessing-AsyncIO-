import asyncio


async def save_data():
    print("Saving important data...")

    await asyncio.sleep(3)

    print("Data saved successfully!")


async def parent_task(save_task):
    try:
        await asyncio.shield(save_task)

    except asyncio.CancelledError:
        print("Parent task was cancelled!")
        raise


async def main():
    save_task = asyncio.create_task(save_data())

    parent = asyncio.create_task(parent_task(save_task))

    await asyncio.sleep(1)

    print("Cancelling parent task...")
    parent.cancel()

    try:
        await parent
    except asyncio.CancelledError:
        print("Parent cancellation handled.")

    print("Waiting for protected save operation...")

    await save_task

    print("All operations completed!")


asyncio.run(main())

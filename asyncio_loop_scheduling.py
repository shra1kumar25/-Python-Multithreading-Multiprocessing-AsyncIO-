import asyncio


def callback_one():
    print("Callback one executed!")


def callback_two():
    print("Callback two executed!")


def delayed_callback():
    print("Delayed callback executed!")


async def main():
    loop = asyncio.get_running_loop()

    print("Scheduling callbacks...")

    loop.call_soon(callback_one)
    loop.call_soon(callback_two)

    loop.call_later(2, delayed_callback)

    print("Main coroutine continues...")

    await asyncio.sleep(3)

    print("Main coroutine completed!")


asyncio.run(main())

import asyncio


async def fetch_data(future):
    print("Fetching data...")

    await asyncio.sleep(2)

    future.set_result("Data received successfully!")


async def main():
    loop = asyncio.get_running_loop()

    future = loop.create_future()

    asyncio.create_task(fetch_data(future))

    print("Waiting for result...")

    result = await future

    print("Result:", result)


asyncio.run(main())

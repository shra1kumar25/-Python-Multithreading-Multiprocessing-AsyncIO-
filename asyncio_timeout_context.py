import asyncio


async def download_file():
    print("Download started...")

    await asyncio.sleep(5)

    print("Download completed!")


async def main():
    try:
        async with asyncio.timeout(2):
            await download_file()

    except TimeoutError:
        print("Operation timed out!")


asyncio.run(main())

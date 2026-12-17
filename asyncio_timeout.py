import asyncio


async def download_file():
    print("Download started...")

    await asyncio.sleep(5)

    print("Download completed!")


async def main():
    try:
        await asyncio.wait_for(
            download_file(),
            timeout=2
        )

    except asyncio.TimeoutError:
        print("Download timed out!")


asyncio.run(main())

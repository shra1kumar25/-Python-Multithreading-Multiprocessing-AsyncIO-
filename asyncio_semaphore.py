import asyncio


async def download_file(number, semaphore):
    async with semaphore:
        print(f"Downloading file {number}...")

        await asyncio.sleep(2)

        print(f"File {number} downloaded!")


async def main():
    semaphore = asyncio.Semaphore(3)

    tasks = [
        download_file(i, semaphore)
        for i in range(1, 11)
    ]

    await asyncio.gather(*tasks)


asyncio.run(main())

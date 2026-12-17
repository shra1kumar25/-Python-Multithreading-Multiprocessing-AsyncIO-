import asyncio


async def download_file(filename, delay):
    print(f"Downloading {filename}...")

    await asyncio.sleep(delay)

    print(f"Completed {filename}")

    return f"{filename} downloaded"


async def main():
    results = await asyncio.gather(
        download_file("file1", 2),
        download_file("file2", 3),
        download_file("file3", 1)
    )

    print("\nResults:")
    print(results)


asyncio.run(main())

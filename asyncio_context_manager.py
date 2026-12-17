import asyncio


class AsyncResource:

    async def __aenter__(self):
        print("Connecting to resource...")
        await asyncio.sleep(1)
        print("Connection established!")
        return self

    async def process(self):
        print("Processing data...")
        await asyncio.sleep(1)
        print("Processing completed!")

    async def __aexit__(self, exc_type, exc_value, traceback):
        print("Closing resource...")
        await asyncio.sleep(1)
        print("Resource closed!")


async def main():
    async with AsyncResource() as resource:
        await resource.process()


asyncio.run(main())

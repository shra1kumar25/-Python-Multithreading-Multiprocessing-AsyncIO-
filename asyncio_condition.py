import asyncio


async def main():
    condition = asyncio.Condition()
    state = {"ready": False}

    async def consumer():
        async with condition:
            print("Consumer: Waiting for data...")

            await condition.wait_for(
                lambda: state["ready"]
            )

            print("Consumer: Data is ready!")
            print("Consumer: Processing data...")

    async def producer():
        await asyncio.sleep(2)

        async with condition:
            print("Producer: Data is available!")

            state["ready"] = True
            condition.notify_all()

    await asyncio.gather(
        consumer(),
        producer()
    )


asyncio.run(main())

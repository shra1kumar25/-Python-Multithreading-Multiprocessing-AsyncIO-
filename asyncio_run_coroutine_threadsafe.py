import asyncio


async def async_task(message):
    print(f"Async task started: {message}")

    await asyncio.sleep(2)

    print("Async task completed!")

    return "Result received successfully!"


def worker_thread(loop):
    print("Worker thread started")

    future = asyncio.run_coroutine_threadsafe(
        async_task("Hello from worker thread"),
        loop
    )

    result = future.result(timeout=5)

    print("Worker received:", result)


async def main():
    loop = asyncio.get_running_loop()

    print("Main event loop started")

    await asyncio.to_thread(worker_thread, loop)

    print("Main event loop completed")


asyncio.run(main())

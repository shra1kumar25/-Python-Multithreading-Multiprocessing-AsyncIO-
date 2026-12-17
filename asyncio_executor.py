import asyncio
import time
from concurrent.futures import ThreadPoolExecutor


def blocking_task(name):
    print(f"{name} started")

    time.sleep(2)

    print(f"{name} completed")

    return f"{name} result"


async def main():
    loop = asyncio.get_running_loop()

    with ThreadPoolExecutor(max_workers=3) as executor:

        tasks = [
            loop.run_in_executor(executor, blocking_task, f"Task {i}")
            for i in range(1, 4)
        ]

        results = await asyncio.gather(*tasks)

        print("\nResults:")
        print(results)


asyncio.run(main())

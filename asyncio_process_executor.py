import asyncio
import os
from concurrent.futures import ProcessPoolExecutor


def cpu_bound_task(number):
    process_id = os.getpid()

    result = sum(i * i for i in range(number))

    return f"Process {process_id}: Result = {result}"


async def main():
    loop = asyncio.get_running_loop()

    with ProcessPoolExecutor(max_workers=3) as executor:

        tasks = [
            loop.run_in_executor(
                executor,
                cpu_bound_task,
                2_000_000
            )
            for _ in range(3)
        ]

        results = await asyncio.gather(*tasks)

        print("\nResults:")

        for result in results:
            print(result)


if __name__ == "__main__":
    asyncio.run(main())

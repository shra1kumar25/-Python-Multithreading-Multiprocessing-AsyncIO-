import asyncio
import sys


async def run_command():
    print("Starting subprocess...")

    process = await asyncio.create_subprocess_exec(
        sys.executable,
        "-c",
        "print('Hello from child process!')",
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )

    stdout, stderr = await process.communicate()

    print("Output:", stdout.decode().strip())

    if stderr:
        print("Error:", stderr.decode())

    print("Return code:", process.returncode)


asyncio.run(run_command())

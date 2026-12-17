import asyncio


async def handle_client(reader, writer):
    address = writer.get_extra_info("peername")

    print(f"Client connected: {address}")

    try:
        data = await reader.readline()
        message = data.decode().strip()

        print(f"Received: {message}")

        # Simulate asynchronous processing
        await asyncio.sleep(2)

        response = f"Server response to: {message}\n"

        writer.write(response.encode())
        await writer.drain()

    finally:
        writer.close()
        await writer.wait_closed()

        print(f"Client disconnected: {address}")


async def client(name):
    reader, writer = await asyncio.open_connection(
        "127.0.0.1",
        8889
    )

    print(f"{name} connected to server")

    writer.write(f"Hello from {name}\n".encode())
    await writer.drain()

    response = await reader.readline()

    print(f"{name} received: {response.decode().strip()}")

    writer.close()
    await writer.wait_closed()


async def main():
    server = await asyncio.start_server(
        handle_client,
        "127.0.0.1",
        8889
    )

    print("TCP server started on port 8889")

    async with server:
        await asyncio.gather(
            client("Client 1"),
            client("Client 2"),
            client("Client 3")
        )


asyncio.run(main())

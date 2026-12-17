import asyncio


async def handle_client(reader, writer):
    print("Client connected!")

    data = await reader.readline()
    message = data.decode().strip()

    print(f"Client sent: {message}")

    response = f"Echo from server: {message}\n"

    writer.write(response.encode())
    await writer.drain()

    writer.close()
    await writer.wait_closed()

    print("Client disconnected!")


async def main():
    server = await asyncio.start_server(
        handle_client,
        "127.0.0.1",
        8888
    )

    print("Server started on port 8888")

    async with server:
        reader, writer = await asyncio.open_connection(
            "127.0.0.1",
            8888
        )

        writer.write(b"Hello from AsyncIO client!\n")
        await writer.drain()

        response = await reader.readline()

        print(f"Server response: {response.decode().strip()}")

        writer.close()
        await writer.wait_closed()

    server.close()
    await server.wait_closed()


asyncio.run(main())

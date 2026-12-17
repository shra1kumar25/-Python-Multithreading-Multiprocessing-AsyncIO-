import asyncio


class UDPServer(asyncio.DatagramProtocol):

    def connection_made(self, transport):
        self.transport = transport
        print("UDP Server started!")

    def datagram_received(self, data, addr):
        message = data.decode()

        print(f"Client message: {message}")

        response = f"UDP Echo: {message}"

        self.transport.sendto(response.encode(), addr)


class UDPClient(asyncio.DatagramProtocol):

    def __init__(self):
        self.response = asyncio.get_running_loop().create_future()

    def connection_made(self, transport):
        self.transport = transport

        message = "Hello from UDP Client!"

        print(f"Sending: {message}")

        self.transport.sendto(message.encode())

    def datagram_received(self, data, addr):
        message = data.decode()

        if not self.response.done():
            self.response.set_result(message)


async def main():
    loop = asyncio.get_running_loop()

    server_transport, _ = await loop.create_datagram_endpoint(
        UDPServer,
        local_addr=("127.0.0.1", 9990)
    )

    client_transport, client_protocol = await loop.create_datagram_endpoint(
        UDPClient,
        remote_addr=("127.0.0.1", 9990)
    )

    try:
        response = await asyncio.wait_for(
            client_protocol.response,
            timeout=3
        )

        print(f"Server response: {response}")

    finally:
        client_transport.close()
        server_transport.close()


asyncio.run(main())

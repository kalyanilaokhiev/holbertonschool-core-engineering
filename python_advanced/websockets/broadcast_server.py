#!/usr/bin/env python3

import asyncio
from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

connected_clients = set()


async def connection_handler(websocket):
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            if isinstance(message, str):
                # sends to all clients
                for client in list(connected_clients):
                    try:
                        await client.send(f"B:{message}")
                    except ConnectionClosed:
                        connected_clients.discard(client)
    except ConnectionClosed:
        pass
    finally:
        connected_clients.discard(websocket)


async def main():
    server = await serve(connection_handler, "127.0.0.1", 8765)
    await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())

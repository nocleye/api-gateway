# a small WebSocket client: sends "ping N" every few seconds, prints what comes back and why the connection ended
#   python client.py ws://gateway:8080/ws/public [--token TOKEN] [--every 5]
import argparse
import asyncio

import websockets

parser = argparse.ArgumentParser()
parser.add_argument("url")
parser.add_argument("--token", help="sent as Authorization: Bearer <token>")
parser.add_argument("--every", type=float, default=5, help="seconds between messages")
parser.add_argument("--count", type=int, default=0, help="stop after N messages, 0 = never")
args = parser.parse_args()


async def main():
    headers = {"Authorization": f"Bearer {args.token}"} if args.token else None
    try:
        async with websockets.connect(args.url, additional_headers=headers) as ws:
            print("connected")
            n = 0
            while args.count == 0 or n < args.count:
                n += 1
                await ws.send(f"ping {n}")
                print(await ws.recv())
                await asyncio.sleep(args.every)
    except websockets.InvalidStatus as e:
        print(f"handshake refused: HTTP {e.response.status_code}")
    except websockets.ConnectionClosed as e:
        print(f"closed by the gateway: code {e.rcvd.code}, reason {e.rcvd.reason!r}" if e.rcvd else "connection dropped")


asyncio.run(main())

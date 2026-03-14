import asyncio
import json
import websockets

from backend.data_aggregator import (
    get_device_count,
    get_message_count,
    get_attack_count,
    get_risk_score
)


async def stream_data(websocket):

    print("Client connected")

    while True:

        data = {
            "devices": get_device_count(),
            "messages": get_message_count(),
            "attacks": get_attack_count(),
            "risk_score": get_risk_score()
        }

        await websocket.send(json.dumps(data))

        await asyncio.sleep(2)


async def main():

    async with websockets.serve(stream_data, "0.0.0.0", 6789):

        print("WebSocket server running on port 6789")

        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
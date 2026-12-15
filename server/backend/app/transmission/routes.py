import io
from time import time_ns

import matplotlib.pyplot as plt
import numpy as np
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from PIL import Image

transmission_router = APIRouter()


class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)


manager = ConnectionManager()


class ImageStream:
    instance = None

    def __new__(cls):
        if cls.instance is None:
            cls.instance = super().__new__(cls)

            plt.ion()
            initial_image = np.zeros(shape=(800, 1280, 3))
            plt.imshow(initial_image)
            plt.draw()
            plt.pause(0.0001)
            plt.clf()

        return cls.instance

    def add_image(self, image):
        plt.imshow(image)
        plt.draw()
        plt.pause(0.0001)
        plt.clf()


@transmission_router.websocket("/images")
async def ws_image_recieve(websocket: WebSocket):
    await manager.connect(websocket)
    # begin data stream
    image_data = b""
    frame = -1
    first = True

    time = time_ns()
    try:
        while True:
            data = await websocket.receive_json()

            if int(data["frame"]) > frame and not first:
                image = Image.open(io.BytesIO(image_data))
                ImageStream().add_image(np.array(image))
                image_data = b""
                new_time = time_ns()
                print(f"time between frames: {(new_time - time) / 1_000_000} ms")
                time = new_time

            frame = int(data["frame"])
            image_chunk_bytes = bytes.fromhex(data["bytes"])
            image_data = b"".join([image_data, image_chunk_bytes])

            if first:
                first = False

    except WebSocketDisconnect:
        manager.disconnect(websocket)
        # finalize data stream

import io
from time import time_ns

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

app = FastAPI()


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
    # fig, ax = plt.subplots()
    # y = [random.randint(1,10) for i in range(20)]
    # x = [*range(1,21)]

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


@app.websocket("/ws/images")
async def ws_image_recieve(websocket: WebSocket):
    await manager.connect(websocket)
    image_data = b""
    try:
        while True:
            data = await websocket.receive_bytes()
            image_data = b"".join([image_data, data])
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        time = time_ns()
        image = Image.open(io.BytesIO(image_data))
        ImageStream().add_image(np.array(image))
        print(
            f"time used to create and display image: {(time_ns() - time) / 1000000} ms"
        )

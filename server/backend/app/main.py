import io
from PIL import Image

from fastapi import FastAPI, WebSocket, WebSocketDisconnect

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
        # TODO: remove display image
        image = Image.open(io.BytesIO(image_data))
        image.show()

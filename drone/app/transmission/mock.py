from utils.mock import MockData
from websockets.sync.client import connect


def start_mock_image_transmission():
    mockdata = MockData()
    with connect("ws://localhost:8000/ws/images") as websocket:
        data = next(iter(mockdata))
        image_bytes = data["image_data"]
        for chunk in image_bytes:
            websocket.send(chunk)

from utils.mock import MockData
from websockets.sync.client import connect


def start_mock_image_transmission():
    mockdata = MockData(repeating=True)
    for datapoint in iter(mockdata):
        with connect("ws://localhost:8000/ws/images") as websocket:
            image_bytes = datapoint["image_data"]
            for chunk in image_bytes:
                websocket.send(chunk)

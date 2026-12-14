from utils.mock import MockData
from websockets.sync.client import connect


def start_mock_image_transmission():
    print("Starting mock transmission module")
    mockdata = MockData(repeating=True)
    for datapoint in iter(mockdata):
        try:
            with connect("ws://localhost:8000/ws/images") as websocket:
                image_bytes = datapoint["image_bytes"]
                for chunk in image_bytes:
                    websocket.send(chunk)
        except ConnectionRefusedError:
            print("Connection refused. Is the backend server running?")
            raise ConnectionRefusedError

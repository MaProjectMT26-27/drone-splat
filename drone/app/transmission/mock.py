from transmission.constants import CHUNK_SIZE
from utils.mock import MockData
from websockets.sync.client import connect
import funcy
import json


def start_mock_image_transmission():
    print("Starting mock transmission module")

    mockdata = MockData(repeating=True)
    for datapoint in iter(mockdata):
        try:
            with connect("ws://localhost:8000/ws/images") as websocket:
                image_bytes = datapoint["image_bytes"]
                image_byte_chunks = list(funcy.chunks(CHUNK_SIZE, image_bytes))
                num_chunks = len(image_byte_chunks)
                for c_idx, chunk in enumerate(image_byte_chunks):
                    message = {
                        "transmission": 1234,
                        "frame": datapoint["frame"],
                        "timestamp_ms": datapoint["timestamp_ms"],
                        "chunk_index": c_idx,
                        "num_chunks": num_chunks,
                        "bytes": chunk.hex(),
                    }
                    websocket.send(json.dumps(message))
        except ConnectionRefusedError:
            print("Connection refused. Is the backend server running?")
            raise ConnectionRefusedError

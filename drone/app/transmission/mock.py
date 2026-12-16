import json
from time import time_ns

import funcy
import rtsp
from transmission.constants import CHUNK_SIZE
from utils.mock import MockData
from websockets.sync.client import connect

RTSP = True
WEBSOCKETS = False


def start_mock_image_transmission():
    assert RTSP or WEBSOCKETS == True
    print("Starting mock transmission module")

    mockdata = MockData(repeating=True)

    if RTSP:
        print("Using RTSP")
        with rtsp.Source("rtsp://localhost:8554/live") as source:
            for datapoint in iter(mockdata):
                frame = datapoint["image"]
                source.put(frame)

    if WEBSOCKETS:
        print("Using WEBSOCKETS")
        try:
            with connect("ws://localhost:8000/ws/images") as websocket:
                for datapoint in iter(mockdata):
                    time = time_ns()

                    image_bytes = datapoint["image_bytes"]
                    image_byte_chunks = list(funcy.chunks(CHUNK_SIZE, image_bytes))
                    num_chunks = len(image_byte_chunks)
                    for c_idx, chunk in enumerate(image_byte_chunks):
                        message = json.dumps(
                            {
                                "transmission": 1234,
                                "frame": datapoint["frame"],
                                "timestamp_ms": datapoint["timestamp_ms"],
                                "chunk_index": c_idx,
                                "num_chunks": num_chunks,
                                "bytes": chunk.hex(),
                            }
                        )
                        websocket.send(message)

                    print(
                        f"Time spend sending frame: {(time_ns() - time) / 1_000_000} ms"
                    )
        except ConnectionRefusedError:
            print("Connection refused. Is the backend server running?")
            raise ConnectionRefusedError

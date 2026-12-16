from io import BytesIO
from pathlib import Path

import pandas as pd
import tqdm
from natsort import natsorted
from PIL import Image

IMAGE_SEQUENCE_PATH = Path("data/mock/jpg_sequence_1490")
MOTION_DATA_PATH = Path("data/mock/motion_data.csv")
FIRST_FRAME = 1490
NUM_FRAMES = 893
FRAMERATE = 50


class MockData:
    def __init__(self, repeating: bool) -> None:
        self.repeating = repeating

        self.image_paths = natsorted([p for p in IMAGE_SEQUENCE_PATH.iterdir()])[
            :NUM_FRAMES
        ]
        self.images = [Image.open(p) for p in self.image_paths]
        self.image_bytes = []

        for image in tqdm.tqdm(self.images):
            image.load()
            with BytesIO() as buf:
                image.save(buf, format="JPEG")
                self.image_bytes.append(buf.getvalue())

        self.motion_data = pd.read_csv(
            MOTION_DATA_PATH,
            index_col="frame",
            usecols=[
                "frame",
                "timestamp_ms",
                "org_acc_x",
                "org_acc_y",
                "org_acc_z",
                "org_pitch",
                "org_yaw",
                "org_roll",
                "org_gyro_x",
                "org_gyro_y",
                "org_gyro_z",
            ],
            skiprows=[r for r in range(1, FIRST_FRAME)],
            nrows=NUM_FRAMES,
        )

    def __iter__(self):
        self.frame = FIRST_FRAME
        return self

    def __next__(self):
        if self.frame >= FIRST_FRAME + NUM_FRAMES:
            if not self.repeating:
                raise StopIteration
            self.frame = FIRST_FRAME

        frame = self.frame
        image = self.images[frame - FIRST_FRAME]
        image_bytes = self.image_bytes[frame - FIRST_FRAME]

        sensor_data = self.motion_data.iloc[frame - FIRST_FRAME].to_dict()

        self.frame += 1
        return {
            "frame": frame,
            "timestamp_ms": sensor_data["timestamp_ms"],
            "sensor_data": sensor_data,
            "image": image,
            "image_bytes": image_bytes,
        }

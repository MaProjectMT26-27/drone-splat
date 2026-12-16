import rtsp

with rtsp.Client(rtsp_server_uri="rtsp://localhost:8554/images") as client:
    client.preview()

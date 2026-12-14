from utils.mock import MockData
import torch


def start_mock_slam():
    xfeat = torch.hub.load(
        "verlab/accelerated_features", "XFeat", pretrained=True, top_k=4096
    )
    output = xfeat.detectAndCompute(torch.randn(1, 3, 480, 640), top_k=4096)[0]
    print(output)

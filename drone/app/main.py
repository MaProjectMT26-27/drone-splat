from multiprocessing import Process

import inquirer
from transmission.mock import start_mock_image_transmission
from slam.mock import start_mock_slam

if __name__ == "__main__":
    questions = [
        inquirer.Checkbox(
            "mock",
            message="Select ('Space') which mock modules to start (for none press 'Enter')",
            choices=[
                ("mock_slam", start_mock_slam),
                ("mock_image_transmission", start_mock_image_transmission),
            ],
            default=[],
        ),
    ]
    answers = inquirer.prompt(questions)
    if answers:
        for mock_module in answers["mock"]:
            p = Process(target=mock_module)
            p.start()

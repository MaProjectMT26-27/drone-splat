from multiprocessing import Process

import inquirer
from slam.mock import start_mock_slam
from transmission.mock import start_mock_image_transmission

if __name__ == "__main__":
    questions = [
        inquirer.Checkbox(
            "mock",
            message="Select ('Space') which mock modules to start (for none press 'Enter')",
            choices=[
                ("mock_image_transmission", start_mock_image_transmission),
                ("mock_slam", start_mock_slam),
            ],
            default=[],
        ),
    ]
    answers = inquirer.prompt(questions)
    if answers:
        for mock_module in answers["mock"]:
            p = Process(target=mock_module)
            p.start()

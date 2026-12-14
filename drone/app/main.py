import inquirer
from transmission.mock import start_mock_image_transmission
from slam.mock import start_mock_slam

if __name__ == "__main__":
    questions = [inquirer.Confirm("mock", message="Use mock data?", default=False)]
    answers = inquirer.prompt(questions)
    if answers and answers["mock"]:
        start_mock_slam()
        # start_mock_image_transmission()

import requests
from typing import List


class downloder:
    def __init__(self):
        self.url: List[str] = []

    def set_url(self, url: List[str]):
        self.url = url

    def add_url(self, url: str):
        self.url.append(url)

    def download(self, file_path: str):
        """
        Download a file from the first URL in the list and save it to the specified file path.
        """
        if not self.url:
            print("No URL to download.")
            return

        url = self.url.pop(0)
        response = requests.get(url)

        if response.status_code == 200:
            with open(file_path, "wb") as file:
                file.write(response.content)
            print(f"File downloaded successfully to {file_path}")
        else:
            print(
                f"Failed to download file from {url}, status code: {response.status_code}"
            )

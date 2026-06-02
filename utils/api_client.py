import time
import requests


class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.headers = {
            "Accept": "application/json",
            "User-Agent": "QA-Release-Automation-Framework"
        }

    def get(self, path: str):
        url = f"{self.base_url}/{path.lstrip('/')}"
        start = time.time()

        response = requests.get(
            url,
            headers=self.headers,
            timeout=20
        )

        response_time = round((time.time() - start) * 1000, 2)
        return response, response_time

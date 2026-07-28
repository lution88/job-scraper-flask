import requests
from bs4 import BeautifulSoup

keywords = [
    "flutter",
    "python",
    "golang",
]

for keyword in keywords:
    url = f"https://remoteok.com/remote-{keyword}-jobs"
    response = requests.get(
        url,
        headers={
            "User-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36"
        },
    )
    print(response.status_code)

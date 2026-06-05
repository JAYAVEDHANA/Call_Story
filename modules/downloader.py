import requests

def download_audio(url, save_path):

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=60
    )

    response.raise_for_status()

    with open(save_path, "wb") as f:
        f.write(response.content)

    return save_path